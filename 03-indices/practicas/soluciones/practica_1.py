"""Práctica 1 resuelta. Guardar el índice y volver a abrirlo.

Un índice en memoria se pierde al cerrar el programa. Aquí se guarda en disco, se vuelve a
cargar en otro objeto y se comprueba que sigue respondiendo lo mismo.

Es la solución de la práctica 1. Se ejecuta desde la raíz del repositorio:

    uv run python 03-indices/practicas/soluciones/practica_1.py
"""

import tempfile
from pathlib import Path

from llama_index.core import (
    Document,
    Settings,
    StorageContext,
    VectorStoreIndex,
    load_index_from_storage,
)
from llama_index.core.embeddings import MockEmbedding
from llama_index.core.node_parser import SentenceSplitter

PREGUNTA = "¿Cuánto cuesta devolver unas botas por un motivo que no sea la talla?"


def datos() -> Path:
    for carpeta in Path(__file__).resolve().parents:
        if (carpeta / "datos" / "politicas").is_dir():
            return carpeta / "datos"
    raise FileNotFoundError("No hay datos: ejecuta antes uv run python datos/descargar.py")


def documentos():
    """Devuelve los documentos de `datos/politicas`, uno por fichero."""
    return [
        Document(text=ruta.read_text(encoding="utf-8"), metadata={"file_name": ruta.name})
        for ruta in sorted((datos() / "politicas").glob("*.md"))
    ]


def crear_indice(documentos):
    """Devuelve un índice en memoria con nombre propio `politicas`."""
    Settings.embed_model = MockEmbedding(embed_dim=16)
    nodos = SentenceSplitter(chunk_size=120, chunk_overlap=0).get_nodes_from_documents(
        documentos, show_progress=False
    )
    indice = VectorStoreIndex(nodos, storage_context=StorageContext.from_defaults(), show_progress=False)
    indice.set_index_id("politicas")
    return indice


def guardar(indice, carpeta):
    """Guarda el índice en la carpeta indicada."""
    indice.storage_context.persist(persist_dir=str(carpeta))


def recargar(carpeta):
    """Devuelve el índice guardado en esa carpeta."""
    contexto = StorageContext.from_defaults(persist_dir=str(carpeta))
    return load_index_from_storage(contexto, index_id="politicas", show_progress=False)


def ids_recuperados(indice, pregunta=PREGUNTA, cuantos=2):
    """Devuelve los ids de los nodos que devuelve el recuperador."""
    recuperador = indice.as_retriever(similarity_top_k=cuantos)
    return [fuente.node.node_id for fuente in recuperador.retrieve(pregunta)]


def comprobar() -> None:
    indice = crear_indice(documentos())
    assert indice.index_id == "politicas", "El índice debería llamarse politicas"
    antes = len(indice.index_struct.nodes_dict)
    assert antes > 4, f"Solo hay {antes} nodos en el índice"

    with tempfile.TemporaryDirectory(prefix="practica-indice-") as carpeta:
        guardar(indice, carpeta)
        escritos = sorted(p.name for p in Path(carpeta).iterdir())
        assert escritos, "No se ha escrito nada en la carpeta"
        assert any("docstore" in nombre for nombre in escritos), (
            "Falta el almacén de documentos entre los ficheros guardados"
        )

        otro = recargar(carpeta)
        assert len(otro.index_struct.nodes_dict) == antes, (
            "El índice recargado no tiene el mismo número de nodos"
        )
        assert {n.ref_doc_id for n in otro.docstore.docs.values()} == {
            n.ref_doc_id for n in indice.docstore.docs.values()
        }, "Los documentos guardados y los recargados no son los mismos"
        recuperados = ids_recuperados(otro)
        assert len(recuperados) == 2, (
            f"El índice recargado devuelve {len(recuperados)} nodos, debería ser 2"
        )
        assert set(recuperados) <= set(otro.index_struct.nodes_dict), (
            "El índice recargado devuelve nodos que no están en él"
        )


if __name__ == "__main__":
    comprobar()
    print("Práctica superada.")