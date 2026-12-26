"""Práctica 1 resuelta. Una fila del catálogo, un documento.

Es la solución de la práctica 1. Se ejecuta desde la raíz del repositorio:

    uv run python 02-ingesta/practicas/soluciones/practica_1.py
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
    with (datos() / "productos.csv").open(encoding="utf-8-sig", newline="") as fichero:
        return list(csv.DictReader(fichero))


def a_documento(fila):
    """Convierte una fila en un `Document`: el texto para el buscador y sus metadatos."""
    return Document(
        text=(
            f"{fila['producto']} ({fila['categoria']}), "
            f"precio {float(fila['precio']):.2f} euros."
        ),
        metadata={
            "producto_id": fila["producto_id"],
            "producto": fila["producto"],
            "categoria": fila["categoria"],
            "precio": float(fila["precio"]),
        },
    )


def catalogo(limite=None):
    """Devuelve la lista de documentos del catálogo, con opcional límite."""
    documentos = [a_documento(fila) for fila in filas()]
    return documentos if limite is None else documentos[:limite]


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