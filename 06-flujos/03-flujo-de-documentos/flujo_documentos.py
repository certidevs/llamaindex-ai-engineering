import hashlib
import logging
from pathlib import Path
from typing import Literal

from llama_index.core import (
    Document,
    Settings,
    SimpleDirectoryReader,
    StorageContext,
    VectorStoreIndex,
    load_index_from_storage,
)
from llama_index.core.llms import ChatMessage
from llama_index.core.node_parser import SentenceSplitter
from pydantic import BaseModel
from workflows import Context, Workflow, step
from workflows.events import Event, StartEvent, StopEvent

from modelos import configurar_embeddings

AQUI = Path(__file__).resolve().parent
ALMACEN = AQUI / "almacen_flujo"

configurar_embeddings()
# Sin esto, el lector de ficheros llena la terminal con el registro de cada llamada
logging.basicConfig(level=logging.WARNING)
logging.getLogger("pypdf").setLevel(logging.ERROR)

DIVISOR = SentenceSplitter(chunk_size=200, chunk_overlap=0)
EXTENSIONES = {".md", ".txt", ".csv", ".pdf"}


def abrir_indice():
    if ALMACEN.exists():
        almacen = StorageContext.from_defaults(persist_dir=str(ALMACEN))
        return load_index_from_storage(almacen, transformations=[DIVISOR])
    return VectorStoreIndex([], transformations=[DIVISOR])


class Tipo(BaseModel):
    tipo: Literal["norma", "catálogo", "mensaje de cliente", "justificante de pago"]


async def etiquetar(texto):
    modelo = Settings.llm.as_structured_llm(Tipo)
    pregunta = f"Clasifica este documento de una tienda de montaña:\n\n{texto[:1000]}"
    respuesta = await modelo.achat(
        [ChatMessage(role="user", content=pregunta)], reasoning={"effort": "none"}
    )
    return respuesta.raw.tipo


class Fichero(Event):
    ruta: str


class Leido(Event):
    nombre: str
    huella: str
    documentos: list[Document]


class Resultado(Event):
    nombre: str
    estado: str
    detalle: str = ""


class FlujoDocumentos(Workflow):
    def __init__(self, indice, **opciones):
        super().__init__(**opciones)
        self.indice = indice

    def anotar(self, ctx, nombre, estado, detalle=""):
        resultado = Resultado(nombre=nombre, estado=estado, detalle=detalle)
        ctx.write_event_to_stream(resultado)
        return resultado

    @step
    async def repartir(self, ev: StartEvent) -> list[Fichero]:
        carpeta = Path(ev.carpeta)
        rutas = sorted(r for r in carpeta.iterdir() if not r.name.startswith("."))
        return [Fichero(ruta=str(r)) for r in rutas]

    @step
    async def leer(self, ctx: Context, ev: Fichero) -> Leido | Resultado:
        ruta = Path(ev.ruta)
        if ruta.suffix not in EXTENSIONES:
            motivo = f"no sé leer {ruta.suffix}"
            return self.anotar(ctx, ruta.name, "revisión", motivo)
        huella = hashlib.sha256(ruta.read_bytes()).hexdigest()
        guardado = self.indice.docstore.get_ref_doc_info(ruta.name)
        if guardado and guardado.metadata["huella"] == huella:
            return self.anotar(ctx, ruta.name, "ya estaba")
        lector = SimpleDirectoryReader(input_files=[ruta], raise_on_error=True)
        try:
            documentos = lector.load_data()
        except Exception:
            return self.anotar(ctx, ruta.name, "revisión", "no se puede abrir")
        if not any(d.text.strip() for d in documentos):
            return self.anotar(ctx, ruta.name, "revisión", "no tiene texto")
        return Leido(nombre=ruta.name, huella=huella, documentos=documentos)

    @step(num_workers=4)
    async def indexar(self, ctx: Context, ev: Leido) -> Resultado:
        texto = "\n".join(d.text for d in ev.documentos)
        tipo = await etiquetar(texto)
        documento = Document(
            id_=ev.nombre,
            text=texto,
            metadata={"file_name": ev.nombre, "tipo": tipo, "huella": ev.huella},
            excluded_embed_metadata_keys=["huella"],
            excluded_llm_metadata_keys=["huella"],
        )
        if self.indice.docstore.get_ref_doc_info(ev.nombre):
            self.indice.delete_ref_doc(ev.nombre, delete_from_docstore=True)
        self.indice.insert(documento)
        self.indice.storage_context.persist(persist_dir=str(ALMACEN))
        return self.anotar(ctx, ev.nombre, "añadido", tipo)

    @step
    async def resumir(self, resultados: list[Resultado]) -> StopEvent:
        return StopEvent(result=sorted(resultados, key=lambda r: r.nombre))
