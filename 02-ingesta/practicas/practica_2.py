"""Práctica 2. Trocear con solape y comprobarlo.

El solape evita que una frase se quede partido entre dos fragmentos, pero también repite
texto. Aquí se comprueba que el solape existe de verdad y que, sin él, no.

Resuélvela y ejecútala desde la raíz del repositorio:

    uv run python 02-ingesta/practicas/practica_2.py

Termina en `comprobar()`, que falla mientras quede alguna función sin resolver.
"""

from pathlib import Path

from llama_index.core import SimpleDirectoryReader
from llama_index.core.node_parser import SentenceSplitter


def datos() -> Path:
    for carpeta in Path(__file__).resolve().parents:
        if (carpeta / "datos" / "politicas").is_dir():
            return carpeta / "datos"
    raise FileNotFoundError("No hay datos: ejecuta antes uv run python datos/descargar.py")


def documentos():
    """Devuelve los documentos de `datos/politicas`, uno por fichero."""
    return SimpleDirectoryReader(
        datos() / "politicas",
        file_metadata=lambda ruta: {"file_name": Path(ruta).name},
    ).load_data()


def trocear(documentos, tamano, solape):
    """Devuelve los nodos de esos documentos con ese tamaño y solape."""
    # TODO: usa SentenceSplitter(chunk_size=tamano, chunk_overlap=solape) y
    # get_nodes_from_documents(documentos, show_progress=False).
    raise NotImplementedError("Pendiente: trocea en trocear()")


def partes_compartidas(anterior, siguiente):
    """Devuelve cuántas frases del principio de `siguiente` repetían el final de `anterior`."""
    # TODO: divide el texto de cada nodo en frases y cuenta cuántas frases seguidas del
    # principio de `siguiente` están también entre las últimas de `anterior`.
    raise NotImplementedError("Pendiente: compara en partes_compartidas()")


def comprobar() -> None:
    politicas = documentos()
    assert len(politicas) == 4, "Deberían cargarse las cuatro políticas"

    sin_solape = trocear(politicas, 120, 0)
    con_solape = trocear(politicas, 120, 40)
    assert len(sin_solape) > 0 and len(con_solape) > 0, "El troceado no ha devuelto nodos"
    assert len(con_solape) >= len(sin_solape), (
        "Con solape deberían salir al menos tantos nodos como sin él"
    )

    for fichero in {n.metadata["file_name"] for n in con_solape}:
        nodos = [n for n in con_solape if n.metadata["file_name"] == fichero]
        if len(nodos) < 2:
            continue
        compartidas = max(partes_compartidas(a, b) for a, b in zip(nodos, nodos[1:]))
        assert compartidas > 0, (
            f"En {fichero} ningún par de nodos seguidos comparte texto: "
            "el solape no está haciendo su trabajo"
        )

    for fichero in {n.metadata["file_name"] for n in sin_solape}:
        nodos = [n for n in sin_solape if n.metadata["file_name"] == fichero]
        for primero, despues in zip(nodos, nodos[1:]):
            assert partes_compartidas(primero, despues) == 0, (
                f"Con solape cero no debería repetirse texto entre nodos de {fichero}"
            )

    largos = trocear(politicas, 600, 0)
    cortos = trocear(politicas, 60, 0)
    assert len(largos) < len(cortos), "Trozos más grandes deberían dar menos nodos"
    assert all(n.get_content().strip() for n in cortos), "Han salido nodos vacíos"


if __name__ == "__main__":
    comprobar()
    print("Práctica superada.")