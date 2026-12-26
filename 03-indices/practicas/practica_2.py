"""Práctica 2. Dos índices en el mismo sitio.

Las políticas y el catálogo son dos cosas distintas y conviene no mezclarlas en un solo
índice. Aquí se guardan los dos en el mismo almacén, cada uno con su nombre, y se abre cada
uno por su cuenta.

Resuélvela y ejecútala desde la raíz del repositorio:

    uv run python 03-indices/practicas/practica_2.py

Termina en `comprobar()`, que falla mientras quede alguna función sin resolver.
"""

import csv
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
from llama_index.core.storage.docstore import SimpleDocumentStore
from llama_index.core.storage.index_store import SimpleIndexStore


def datos() -> Path:
    for carpeta in Path(__file__).resolve().parents:
        if (carpeta / "datos" / "politicas").is_dir():
            return carpeta / "datos"
    raise FileNotFoundError("No hay datos: ejecuta antes uv run python datos/descargar.py")


def documentos_politicas():
    """Un documento por fichero de `datos/politicas`."""
    return [
        Document(text=ruta.read_text(encoding="utf-8"), metadata={"file_name": ruta.name})
        for ruta in sorted((datos() / "politicas").glob("*.md"))
    ]


def documento_catalogo():
    """Un único documento con una línea por producto del catálogo."""
    # TODO: abre datos() / "productos.csv" con csv.DictReader y devuelve un Document cuyo
    # texto tenga una línea por fila con su identificador y su nombre.
    raise NotImplementedError("Pendiente: construye el catálogo en documento_catalogo()")


def crear_almacen():
    """Devuelve un StorageContext con su propio almacén de documentos y de índices."""
    # TODO: crea StorageContext.from_defaults(index_store=SimpleIndexStore(),
    # docstore=SimpleDocumentStore()).
    raise NotImplementedError("Pendiente: crea el almacén en crear_almacen()")


def indices(contexto):
    """Devuelve los dos índices, `politicas` y `catalogo`, construidos sobre `contexto`."""
    # TODO: trocea cada conjunto de documentos con SentenceSplitter(chunk_size=120,
    # chunk_overlap=0), crea un VectorStoreIndex por conjunto con ese contexto y pon a cada
    # uno su nombre con set_index_id(). Devuelve la lista de los dos.
    raise NotImplementedError("Pendiente: construye los índices en indices()")


def comprobar() -> None:
    Settings.embed_model = MockEmbedding(embed_dim=16)
    contexto = crear_almacen()
    construidos = indices(contexto)
    assert len(construidos) == 2, "Deberían construiirse dos índices"
    assert sorted(i.index_id for i in construidos) == ["catalogo", "politicas"], (
        "Cada índice necesita su nombre: politicas y catalogo"
    )

    politicas, catalogo = construidos
    assert politicas.index_id == "politicas" and catalogo.index_id == "catalogo"
    assert (
        len(politicas.index_struct.nodes_dict) > len(catalogo.index_struct.nodes_dict)
    ), "Las políticas son cuatro ficheros y el catálogo es uno: debería tener más nodos"

    ids_politicas = set(politicas.index_struct.nodes_dict)
    ids_catalogo = set(catalogo.index_struct.nodes_dict)
    assert not ids_politicas & ids_catalogo, (
        "Los dos índices comparten nodos: se han construido sobre los mismos documentos"
    )

    with tempfile.TemporaryDirectory(prefix="practica-indices-") as carpeta:
        contexto.persist(persist_dir=str(carpeta))
        abierto = StorageContext.from_defaults(persist_dir=str(carpeta))
        nombres = sorted(e.index_id for e in abierto.index_store.index_structs())
        assert nombres == ["catalogo", "politicas"], (
            f"Al guardar se han perdido los nombres: {nombres}"
        )
        reabierto = load_index_from_storage(abierto, index_id="catalogo", show_progress=False)
        assert (
            len(reabierto.index_struct.nodes_dict) == len(catalogo.index_struct.nodes_dict)
        ), "El catálogo recargado no tiene los mismos nodos"
        assert "Botas" in documento_catalogo().text, (
            "El documento del catálogo debería traer los nombres de los productos"
        )


if __name__ == "__main__":
    comprobar()
    print("Práctica superada.")