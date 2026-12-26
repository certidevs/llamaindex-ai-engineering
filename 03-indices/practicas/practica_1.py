"""Práctica 1. Guardar el índice y volver a abrirlo.

Un índice en memoria se pierde al cerrar el programa. Aquí se guarda en disco, se vuelve a
cargar en otro objeto y se comprueba que sigue respondiendo lo mismo.

Resuélvela y ejecútala desde la raíz del repositorio:

    uv run python 03-indices/practicas/practica_1.py

Termina en `comprobar()`, que falla mientras quede alguna función sin resolver.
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
    # TODO: pon Settings.embed_model = MockEmbedding(embed_dim=16), trocea los documentos
    # con SentenceSplitter(chunk_size=120, chunk_overlap=0), crea el índice con su propio
    # StorageContext.from_defaults() y ponle el id con indice.set_index_id("politicas").
    raise NotImplementedError("Pendiente: crea el índice en crear_indice()")


def guardar(indice, carpeta):
    """Guarda el índice en la carpeta indicada."""
    # TODO: guarda el storage context del índice en esa carpeta.
    raise NotImplementedError("Pendiente: guarda en guardar()")


def recargar(carpeta):
    """Devuelve el índice guardado en esa carpeta."""
    # TODO: vuelve a abrirlo con load_index_from_storage() y su StorageContext apuntando a
    # la carpeta, pidiendo el índice con index_id="politicas".
    raise NotImplementedError("Pendiente: recarga en recargar()")


def ids_recuperados(indice, pregunta=PREGUNTA, cuantos=2):
    """Devuelve los ids de los nodos que devuelve el recuperador."""
    # TODO: usa el recuperador del índice y devuelve la lista de node_id.
    raise NotImplementedError("Pendiente: recupera en ids_recuperados()")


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