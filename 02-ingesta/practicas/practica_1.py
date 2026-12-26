"""Práctica 1. Una fila del catálogo, un documento.

El catálogo de la tienda es un CSV. Convertir cada fila en un documento con sus metadatos es
la forma más sencilla de indexar datos que no son texto, y la que más luego se nota al filtrar.

Resuélvela y ejecútala desde la raíz del repositorio:

    uv run python 02-ingesta/practicas/practica_1.py

Termina en `comprobar()`, que falla mientras quede alguna función sin resolver.
"""

import csv
from pathlib import Path

from llama_index.core import Document


def datos() -> Path:
    for carpeta in Path(__file__).resolve().parents:
        if (carpeta / "datos" / "politicas").is_dir():
            return carpeta / "datos"
    raise FileNotFoundError("No hay datos: ejecuta antes uv run python datos/descargar.py")


def filas():
    """Devuelve las filas del catálogo como diccionarios, con la cabecera leída."""
    # TODO: abre datos() / "productos.csv" con encoding="utf-8-sig" y newline="",
    # léelo con csv.DictReader y devuelve la lista de filas.
    raise NotImplementedError("Pendiente: lee el catálogo en filas()")


def a_documento(fila):
    """Convierte una fila en un `Document`: el texto para el buscador y sus metadatos."""
    # TODO: devuelve un Document cuyo texto describa el producto y con los metadatos
    # producto_id, producto y precio. El precio tiene que ser un número, no un texto.
    raise NotImplementedError("Pendiente: convierte la fila en a_documento()")


def catalogo(limite=None):
    """Devuelve la lista de documentos del catálogo, con opcional límite."""
    # TODO: convierte todas las filas de filas() con a_documento() y respeta el límite
    # si no es None.
    raise NotImplementedError("Pendiente: monta el catálogo en catalogo()")


def comprobar() -> None:
    todas = catalogo()
    assert todas, "El catálogo está vacío: revisa la lectura del CSV"
    assert len(todas) > 5, "Han salido muy pocos documentos para un catálogo entero"

    ids = [documento.metadata["producto_id"] for documento in todas]
    assert len(set(ids)) == len(ids), "Hay produtos repetidos: cada fila es un documento"
    assert all(documento.metadata["producto"] for documento in todas), (
        "Falta el nombre del producto en los metadatos"
    )
    assert all(isinstance(documento.metadata["precio"], float) for documento in todas), (
        "El precio debería ser un número: conviértelo al leer la fila"
    )
    assert all(documento.text.strip() for documento in todas), "Han salido documentos vacíos"
    assert all(
        f"{documento.metadata['precio']:.2f}".replace(".", ",") in documento.text
        or str(documento.metadata["producto"]) in documento.text
        for documento in todas
    ), "El texto del documento debería poder encontrarse a sí mismo"

    cinco = catalogo(limite=5)
    assert len(cinco) == 5, f"Con limite=5 deberían volver 5 documentos, vuelven {len(cinco)}"
    assert [d.metadata["producto_id"] for d in cinco] == ids[:5], (
        "El límite debería coger las primeras filas, en su mismo orden"
    )

    primera = a_documento(filas()[0])
    assert isinstance(primera, Document), "a_documento() debería devolver un Document"


if __name__ == "__main__":
    comprobar()
    print("Práctica superada.")