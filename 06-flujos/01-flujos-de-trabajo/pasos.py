from pathlib import Path
from typing import Literal

from llama_index.core import Settings, SimpleDirectoryReader, VectorStoreIndex
from llama_index.core.llms import ChatMessage
from llama_index.core.node_parser import SentenceSplitter
from pydantic import BaseModel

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

GUIA = """Clasifica el mensaje de un cliente de una tienda de montaña.
envio: plazos, precio del envío, seguimiento, dirección o anulación de un pedido.
devolucion: quiere devolver o cambiar algo, o ha recibido otra cosa.
garantia: algo se ha roto o no funciona.
producto: qué comprar o cómo es un artículo.
cobro: cargos, reembolsos pendientes, facturas o descuentos.
urgencia alta: hay un riesgo de seguridad o de dinero, o hace falta hoy o mañana."""


class Clasificacion(BaseModel):
    categoria: Literal["envio", "devolucion", "garantia", "producto", "cobro"]
    urgencia: Literal["alta", "normal"]


async def clasificar(mensaje):
    modelo = Settings.llm.as_structured_llm(Clasificacion)
    respuesta = await modelo.achat(
        [ChatMessage(role="user", content=f"{GUIA}\n\nMensaje: {mensaje}")],
        reasoning={"effort": "none"},
    )
    return respuesta.raw


async def buscar(mensaje):
    return await buscador.aretrieve(mensaje)


async def redactar(mensaje, nodos):
    normas = "\n\n".join(n.node.get_content() for n in nodos)
    respuesta = await Settings.llm.acomplete(
        f"Normas de la tienda:\n{normas}\n\nContesta al cliente: {mensaje}"
    )
    return respuesta.text
