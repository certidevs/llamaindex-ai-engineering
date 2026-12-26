"""Práctica 1. Un juego de herramientas sin nombres repetidos.

Un agente elige herramienta por el nombre y la descripción que recibe de cada una. Si dos se
llaman igual, la última se queda sola y la otra desaparece sin ningún error. Aquí montas el juego
de herramientas del asistente y lo compruebas antes de dárselo a un modelo.

Resuélvela y ejecútala desde la raíz del repositorio:

    uv run python 05-agentes/practicas/practica_1.py

Termina en `comprobar()`, que falla mientras quede alguna función sin resolver.
"""

import csv
from pathlib import Path

from llama_index.core import Document, Settings, VectorStoreIndex
from llama_index.core.embeddings import MockEmbedding
from llama_index.core.llms.mock import MockLLM
from llama_index.core.node_parser import SentenceSplitter
from llama_index.core.tools import FunctionTool, QueryEngineTool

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


def consultar_producto(producto: str) -> str:
    """Precio y categoría de un producto del catálogo de la tienda, por su nombre."""
    with (datos() / "productos.csv").open(encoding="utf-8", newline="") as fichero:
        for fila in csv.DictReader(fichero):
            if fila["producto"].lower() == producto.lower():
                return f"{fila['producto']}: categoría {fila['categoria']}, {fila['precio']} euros."
    return f"No consta el producto {producto} en el catálogo."


def configurar() -> None:
    """Vectores deterministas y un modelo de mentira: no se descarga nada ni se gasta saldo."""
    Settings.embed_model = MockEmbedding(embed_dim=16)
    Settings.llm = MockLLM()


def crear_indice(documentos) -> VectorStoreIndex:
    """Un índice de prueba con los documentos que recibe."""
    nodos = SentenceSplitter(chunk_size=120, chunk_overlap=0).get_nodes_from_documents(
        documentos, show_progress=False
    )
    return VectorStoreIndex(nodos, show_progress=False)


def documentos_catalogo():
    """Una ficha por producto del catálogo, con nombre, categoría y precio."""
    with (datos() / "productos.csv").open(encoding="utf-8", newline="") as fichero:
        return [
            Document(
                text=(
                    f"{fila['producto']}, categoría {fila['categoria']}, "
                    f"precio {fila['precio']} euros."
                ),
                metadata={"file_name": "productos.csv"},
            )
            for fila in csv.DictReader(fichero)
        ]


def documentos():
    """Un documento por fichero de datos() / "politicas", con file_name y categoria."""
    # TODO: lee los .md de datos() / "politicas" y devuelve un Document por fichero con los
    # metadatos file_name y categoria, usando el diccionario CATEGORIAS.
    raise NotImplementedError("Pendiente: carga los documentos en documentos()")


def crear_herramientas(indice_normas, indice_productos):
    """Devuelve las tres herramientas del asistente, cada una con su nombre."""
    # TODO: devuelve [normas, catalogo, producto], en ese orden:
    #   normas    -> QueryEngineTool de indice_normas, name="normas", descripción que nombre
    #                los plazos de devolución, los envíos y la garantía;
    #   catalogo  -> QueryEngineTool de indice_productos, name="catalogo", descripción que diga
    #                que trae la categoría y el precio de cada producto;
    #   producto  -> FunctionTool.from_defaults de consultar_producto con name="producto".
    raise NotImplementedError("Pendiente: crea las herramientas en crear_herramientas()")


def nombres_repetidos(herramientas):
    """Devuelve, en orden alfabético, los nombres que aparecen más de una vez."""
    # TODO: cuenta los nombres de las herramientas y devuelve la lista ordenada de los que se
    # repiten; lista vacía si no hay ninguno.
    raise NotImplementedError("Pendiente: cuenta los nombres en nombres_repetidos()")


def comprobar() -> None:
    configurar()
    politicas = documentos()
    assert len(politicas) == 4, "Deberían cargarse las cuatro políticas"
    assert all(
        d.metadata["categoria"] == CATEGORIAS[d.metadata["file_name"]] for d in politicas
    ), "Las categorías no coinciden con el diccionario CATEGORIAS"

    indice_normas = crear_indice(politicas)
    indice_productos = crear_indice(documentos_catalogo())
    herramientas = crear_herramientas(indice_normas, indice_productos)

    assert len(herramientas) == 3, f"Hacen falta tres herramientas, hay {len(herramientas)}"
    nombres = [h.metadata.name for h in herramientas]
    assert nombres_repetidos(herramientas) == [], f"Hay nombres repetidos: {nombres}"
    assert set(nombres) == {"normas", "catalogo", "producto"}, f"Nombres que no esperaba: {nombres}"

    descripciones = {h.metadata.name: h.metadata.description.lower() for h in herramientas}
    assert "devolución" in descripciones["normas"], (
        "La descripción de normas debería nombrar los plazos de devolución"
    )
    assert "precio" in descripciones["catalogo"], (
        "La descripción del catálogo debería decir qué trae"
    )

    esquemas = [h.metadata.to_openai_tool()["function"] for h in herramientas]
    for esquema in esquemas:
        assert esquema["parameters"]["properties"], (
            f"El esquema de {esquema['name']} no trae ningún parámetro"
        )
    producto = esquemas[-1]
    assert list(producto["parameters"]["properties"]) == ["producto"], (
        "Los parámetros de la función salen de su firma: deberían ser solo producto"
    )
    assert producto["description"], "La descripción de la función viene de su documentación"

    with (datos() / "productos.csv").open(encoding="utf-8", newline="") as fichero:
        precio = next(
            fila["precio"] for fila in csv.DictReader(fichero) if fila["producto"] == "Botas Aneto"
        )
    assert precio in consultar_producto("Botas Aneto"), "La función no devuelve el precio del CSV"
    assert "no consta" in consultar_producto("Bicicleta").lower(), (
        "Un producto que no está debería decirlo"
    )

    inventadas = [
        QueryEngineTool.from_defaults(
            indice_normas.as_query_engine(similarity_top_k=1),
            name="normas",
            description="Normas de la tienda.",
        ),
        QueryEngineTool.from_defaults(
            indice_productos.as_query_engine(similarity_top_k=1),
            name="normas",
            description="El catálogo.",
        ),
    ]
    assert nombres_repetidos(inventadas) == ["normas"], (
        "nombres_repetidos no ha encontrado las dos con el mismo nombre"
    )


if __name__ == "__main__":
    comprobar()
    print("Práctica superada.")
