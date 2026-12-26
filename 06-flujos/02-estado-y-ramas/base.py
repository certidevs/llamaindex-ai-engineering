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

GUIA = """Los mensajes de esta muestra se recibieron el viernes 2 de enero de 2026.
Decides qué hacer con el mensaje de un cliente a partir de fragmentos de las
normas de la tienda.
redactar: los fragmentos contestan lo que pregunta.
preguntar: la respuesta cambia según un dato que solo sabe el cliente y no ha dicho.
buscar: los fragmentos no tratan lo que pregunta.
En falta escribe el dato o la norma que falta, en doce palabras como mucho."""


class Valoracion(BaseModel):
    decision: Literal["redactar", "preguntar", "buscar"]
    falta: str


async def buscar(consulta):
    return await buscador.aretrieve(consulta)


def juntar(nodos):
    return "\n\n".join(n.node.get_content() for n in nodos)


async def valorar(mensaje, nodos):
    pregunta = f"{GUIA}\n\nFragmentos:\n{juntar(nodos)}\n\nMensaje: {mensaje}"
    modelo = Settings.llm.as_structured_llm(Valoracion)
    respuesta = await modelo.achat(
        [ChatMessage(role="user", content=pregunta)], reasoning={"effort": "none"}
    )
    return respuesta.raw


async def reescribir(mensaje, falta):
    respuesta = await Settings.llm.acomplete(
        "Las normas de la tienda tratan de devoluciones, envíos, garantía y calzado. "
        "Escribe solo una búsqueda de tres a ocho palabras que encuentre la norma que "
        f"resolvería este mensaje.\nMensaje: {mensaje}\nFalta: {falta}"
    )
    return respuesta.text.strip()


async def redactar(mensaje, nodos):
    respuesta = await Settings.llm.acomplete(
        f"Normas de la tienda:\n{juntar(nodos)}\n\nContesta al cliente: {mensaje}"
    )
    return respuesta.text
