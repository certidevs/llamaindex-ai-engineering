"""Práctica 2 resuelta. Dos índices en el mismo sitio.

Las políticas y el catálogo son dos cosas distintas y conviene no mezclarlas en un solo
índice. Aquí se guardan los dos en el mismo almacén, cada uno con su nombre, y se abre cada
uno por su cuenta.

Es la solución de la práctica 2. Se ejecuta desde la raíz del repositorio:

    uv run python 03-indices/practicas/soluciones/practica_2.py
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
    with (datos() / "productos.csv").open(encoding="utf-8-sig", newline="") as fichero:
        filas = list(csv.DictReader(fichero))
    texto = "\n".join(f"Código {fila['producto_id']}: {fila['producto']}" for fila in filas)
    return Document(text=texto, metadata={"file_name": "productos.csv"})


def crear_almacen():
    """Devuelve un StorageContext con su propio almacén de documentos y de índices."""
    return StorageContext.from_defaults(
        index_store=SimpleIndexStore(), docstore=SimpleDocumentStore()
    )


def indices(contexto):
    """Devuelve los dos índices, `politicas` y `catalogo`, construidos sobre `contexto`."""
    divisor = SentenceSplitter(chunk_size=120, chunk_overlap=0)
    conjuntos = (
        ("politicas", documentos_politicas()),
        ("catalogo", [documento_catalogo()]),
    )
    indices = []
    for nombre, documentos in conjuntos:
        nodos = divisor.get_nodes_from_documents(documentos, show_progress=False)
        indice = VectorStoreIndex(nodos, storage_context=contexto, show_progress=False)
        indice.set_index_id(nombre)
        indices.append(indice)
    return indices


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