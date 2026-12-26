"""Práctica 1. Un corpus con su procedencia.

Carga las políticas de `datos/politicas`, trocéalas y comprueba que cada fragmento sabe de
qué fichero viene. Es lo primero que hay que mirar antes de confiar en una respuesta.

Resuélvela y ejecútala desde la raíz del repositorio:

    uv run python 01-fundamentos/practicas/practica_1.py

Termina en `comprobar()`, que falla mientras quede alguna función sin resolver.
"""

from pathlib import Path

from llama_index.core import Document
from llama_index.core.node_parser import SentenceSplitter


def datos() -> Path:
    """La carpeta datos del repositorio, se busque desde donde se busque."""
    for carpeta in Path(__file__).resolve().parents:
        if (carpeta / "datos" / "politicas").is_dir():
            return carpeta / "datos"
    raise FileNotFoundError("No hay datos: ejecuta antes uv run python datos/descargar.py")


def cargar():
    """Devuelve un `Document` por fichero de `datos/politicas`, con su `file_name`."""
    # TODO: recorre en orden los .md de datos() / "politicas" y devuelve su lista de
    # Document, con el texto del fichero y el metadato file_name.
    raise NotImplementedError("Pendiente: carga los documentos en cargar()")


def trocear(documentos, tamano=120):
    """Devuelve los nodos de esos documentos con `SentenceSplitter` y sin solape."""
    # TODO: trocea con SentenceSplitter(chunk_size=tamano, chunk_overlap=0) y quita la
    # barra de progreso con show_progress=False.
    raise NotImplementedError("Pendiente: trocea en trocear()")


def por_fichero(nodos):
    """Devuelve un diccionario con el número de nodos de cada fichero."""
    # TODO: cuenta los nodos de cada file_name y devuelve el recuento.
    raise NotImplementedError("Pendiente: cuenta en por_fichero()")


def comprobar() -> None:
    documentos = cargar()
    assert len(documentos) == 4, f"Se esperan 4 documentos, hay {len(documentos)}"
    assert all(d.metadata.get("file_name") for d in documentos), (
        "Cada documento necesita su file_name: sin él no se sabe de dónde sale un fragmento"
    )
    nombres = [d.metadata["file_name"] for d in documentos]
    assert nombres == sorted(nombres), "Carga los ficheros en orden para que salga igual en tu equipo"

    nodos = trocear(documentos)
    assert nodos, "El troceado no ha devuelto ningún nodo"
    assert all(nodo.get_content().strip() for nodo in nodos), "Han salido nodos vacíos"
    assert all(nodo.metadata.get("file_name") for nodo in nodos), (
        "Los nodos se han quedado sin el metadato del fichero: hay que pasárselo al analizador"
    )

    tarifa = [nodo for nodo in nodos if "4,95 €" in nodo.get_content()]
    assert tarifa, "Ningún nodo contiene la tarifa de 4,95 €: revisa el tamaño del trozo"
    recogida = [nodo for nodo in nodos if "4,95 € por la recogida" in nodo.get_content()]
    assert recogida, "No hay ningún nodo con la tarifa de la recogida"
    assert all(
        nodo.metadata["file_name"] == "devoluciones.md" for nodo in recogida
    ), "La tarifa de la recogida debería estar en un nodo de devoluciones.md"

    recuento = por_fichero(nodos)
    assert sum(recuento.values()) == len(nodos), "El recuento no cuadra con el número de nodos"
    assert set(recuento) == set(nombres), "Faltan ficheros en el recuento"


if __name__ == "__main__":
    comprobar()
    print("Práctica superada.")