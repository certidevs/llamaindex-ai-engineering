from pathlib import Path

from llama_index.core import Settings, SimpleDirectoryReader, VectorStoreIndex
from llama_index.core.node_parser import SentenceSplitter
from llama_index.core.schema import NodeWithScore
from workflows import Context, Workflow, step
from workflows.events import Event, StartEvent, StopEvent

from modelos import configurar_embeddings

AQUI = Path(__file__).resolve().parent
DATOS = AQUI.parents[1] / "datos"

configurar_embeddings()
documentos = SimpleDirectoryReader(
    DATOS / "politicas", file_metadata=lambda ruta: {"file_name": Path(ruta).name}
).load_data()
divisor = SentenceSplitter(chunk_size=200, chunk_overlap=0)
indice = VectorStoreIndex(divisor.get_nodes_from_documents(documentos))
buscador = indice.as_retriever(similarity_top_k=4)


class Consulta(StartEvent):
    mensaje: str  # el servidor exige este campo y la interfaz lo pide


class Encontrado(Event):
    nodos: list[NodeWithScore]


class Avance(Event):
    paso: str


class Atencion(Workflow):
    @step
    async def buscar_normas(self, ctx: Context, ev: Consulta) -> Encontrado:
        await ctx.store.set("mensaje", ev.mensaje)
        ctx.write_event_to_stream(Avance(paso="buscando en las normas"))
        return Encontrado(nodos=await buscador.aretrieve(ev.mensaje))

    @step
    async def redactar_respuesta(self, ctx: Context, ev: Encontrado) -> StopEvent:
        ctx.write_event_to_stream(Avance(paso="redactando la respuesta"))
        mensaje = await ctx.store.get("mensaje")
        normas = "\n\n".join(n.node.get_content() for n in ev.nodos)
        respuesta = await Settings.llm.acomplete(
            f"Normas de la tienda:\n{normas}\n\nContesta en una frase: {mensaje}"
        )
        ctx.write_event_to_stream(Avance(paso="respuesta lista"))
        return StopEvent(result={"mensaje": mensaje, "respuesta": respuesta.text})
