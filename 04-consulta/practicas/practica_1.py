"""Práctica 1. Filtrar antes de buscar.

La búsqueda vectorial trae lo que se parece. Cuando la pregunta es de un tema concreto, un
filtro de metadatos evita que cuelen fragmentos de otro. Aquí se comprueba que el filtro
filtra de verdad y que no devuelve de más.

Resuélvela y ejecútala desde la raíz del repositorio:

    uv run python 04-consulta/practicas/practica_1.py

Termina en `comprobar()`, que falla mientras quede alguna función sin resolver.
"""

from pathlib import Path

from llama_index.core import Document, Settings, VectorStoreIndex
from llama_index.core.embeddings import MockEmbedding
from llama_index.core.node_parser import SentenceSplitter
from llama_index.core.vector_stores import (
    FilterCondition,
    MetadataFilter,
    MetadataFilters,
)

CATEGORIAS = {
    "calzado.md": "calzado",
    "devoluciones.md": "postventa",
    "envios.md": "envios",
    "garantia.md": "garantia",
}


def datos() -> Path:
    for carpeta in Path(__file__).resolve().parents:
        if (carpeta / "datos" / "politicas").is_dir():
            return carpeta / "datos"
    raise FileNotFoundError("No hay datos: ejecuta antes uv run python datos/descargar.py")


def documentos():
    """Un documento por fichero, con su `file_name` y su `categoria`."""
    # TODO: lee los .md de datos() / "politicas" y devuelve un Document por fichero con los
    # metadatos file_name y categoria, usando el diccionario CATEGORIAS.
    raise NotImplementedError("Pendiente: carga los documentos en documentos()")


def crear_indice(documentos):
    """Devuelve un índice con esos documentos."""
    # TODO: pon Settings.embed_model = MockEmbedding(embed_dim=16), trocea con
    # SentenceSplitter(chunk_size=120, chunk_overlap=0) y devuelve el VectorStoreIndex.
    raise NotImplementedError("Pendiente: crea el índice en crear_indice()")


def buscar(indice, pregunta, categoria=None, cuantos=4):
    """Devuelve los nodos de la pregunta, filtrados por categoría si se pide."""
    # TODO: monta el recuperador con similarity_top_k=cuantos y, si categoria no es None,
    # con un filtro de metadato sobre la clave categoria; devuelve la lista de nodos
    # recuperados, sin el objeto de similitud.
    raise NotImplementedError("Pendiente: busca en buscar()")


def comprobar() -> None:
    politicas = documentos()
    assert len(politicas) == 4, "Deberían cargarse las cuatro políticas"
    assert all(
        d.metadata["categoria"] == CATEGORIAS[d.metadata["file_name"]] for d in politicas
    ), "Las categorías no coinciden con el diccionario CATEGORIAS"

    indice = crear_indice(politicas)

    sin_filtro = buscar(indice, "¿Qué pasa con las botas que llegan mal?", cuantos=4)
    assert len(sin_filtro) == 4, f"Sin filtro deberían volver 4 nodos, vuelven {len(sin_filtro)}"

    solo_envios = buscar(indice, "¿Cuánto tarda un envío a casa?", categoria="envios", cuantos=4)
    assert solo_envios, "El filtro por envios no ha devuelto ningún nodo"
    assert all(nodo.metadata["categoria"] == "envios" for nodo in solo_envios), (
        "Han colado nodos de otra categoría"
    )
    assert all(
        nodo.metadata["file_name"] == "envios.md" for nodo in solo_envios
    ), "La categoría envios solo debería estar en envios.md"

    vacio = buscar(indice, "¿Y ahora?", categoria="almacen", cuantos=4)
    assert vacio == [], "Una categoría que no existe no debería devolver nodos"

    corto = buscar(indice, "¿Cuánto tarda un envío a casa?", categoria="envios", cuantos=2)
    assert len(corto) <= 2, "El filtro no debería traer más nodos de los pedidos"

    dos = buscar(
        indice,
        "¿Qué cubre la garantía y qué plazos tengo?",
        categoria=None,
        cuantos=2,
    )
    assert len(dos) == 2, f"Con cuantos=2 deberían volver 2 nodos, vuelven {len(dos)}"


if __name__ == "__main__":
    comprobar()
    print("Práctica superada.")