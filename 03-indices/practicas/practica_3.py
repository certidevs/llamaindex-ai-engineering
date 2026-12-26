"""Práctica 3. Añadir y quitar documentos de un índice.

Un índice no es una foto fija: hay que poder meter un producto nuevo y quitar uno que ya no
se vende, sin rehacerlo entero. Aquí se mira cómo cambian el índice y el almacén de documentos
al hacerlo.

Resuélvela y ejecútala desde la raíz del repositorio:

    uv run python 03-indices/practicas/practica_3.py

Termina en `comprobar()`, que falla mientras quede alguna función sin resolver.
"""

from pathlib import Path

from llama_index.core import Document, Settings, VectorStoreIndex
from llama_index.core.embeddings import MockEmbedding
from llama_index.core.node_parser import SentenceSplitter

NOTA = (
    "Nota interna de probadora: la talla 38 del Botas Aneto se agota en enero "
    "y se reponen las pares el día 15."
)


def datos() -> Path:
    for carpeta in Path(__file__).resolve().parents:
        if (carpeta / "datos" / "politicas").is_dir():
            return carpeta / "datos"
    raise FileNotFoundError("No hay datos: ejecuta antes uv run python datos/descargar.py")


def documentos():
    """Un documento por fichero de `datos/politicas`."""
    return [
        Document(text=ruta.read_text(encoding="utf-8"), metadata={"file_name": ruta.name})
        for ruta in sorted((datos() / "politicas").glob("*.md"))
    ]


def crear_indice(documentos):
    """Devuelve un índice en memoria con los documentos dados."""
    # TODO: pon Settings.embed_model = MockEmbedding(embed_dim=16), trocea y devuelve el
    # VectorStoreIndex con show_progress=False.
    raise NotImplementedError("Pendiente: crea el índice en crear_indice()")


def nodos_de(texto, file_name):
    """Devuelve los nodos de un texto nuevo, con su `file_name` en los metadatos."""
    # TODO: crea el Document, trocéalo con SentenceSplitter(chunk_size=120,
    # chunk_overlap=0) y devuelve la lista de nodos.
    raise NotImplementedError("Pendiente: trocea en nodos_de()")


def anadir(indice, nodos):
    """Añade esos nodos al índice y devuelve cuántos nodos tiene después."""
    # TODO: mételos en el índice y devuelve el número de nodos que tiene.
    raise NotImplementedError("Pendiente: añade en anadir()")


def quitar(indice, documento, nodos):
    """Quita del índice el documento dado y devuelve cuántos nodos quedan."""
    # TODO: borra sus referencias del índice y del almacén de documentos, y devuelve el
    # número de nodos que quedan.
    raise NotImplementedError("Pendiente: quita en quitar()")


def comprobar() -> None:
    indice = crear_indice(documentos())
    inicial = len(indice.index_struct.nodes_dict)
    assert inicial > 4, f"Solo hay {inicial} nodos al principio"

    nuevos = nodos_de(NOTA, "notas.md")
    assert nuevos, "El texto de prueba no ha dado ningún nodo"
    assert all(nodo.metadata["file_name"] == "notas.md" for nodo in nuevos)

    depois = anadir(indice, nuevos)
    assert depois == inicial + len(nuevos), (
        f"Después de añadir deberían quedar {inicial + len(nuevos)} nodos, quedan {depois}"
    )
    assert {nodo.node_id for nodo in nuevos} <= set(indice.index_struct.nodes_dict), (
        "Los nodos añadidos no están en el índice"
    )

    recuperador = indice.as_retriever(similarity_top_k=3)
    assert len(recuperador.retrieve(NOTA)) == 3, "El recuperador debería seguir trayendo nodos"

    antes = depois
    quedan = quitar(indice, nuevos[0], nuevos)
    assert quedan == antes - len(nuevos), (
        f"Al quitar el documento deberían quedar {antes - len(nuevos)} nodos, quedan {quedan}"
    )
    assert quedan == inicial, "Al quitar la nota, el índice debería volver a su tamaño inicial"
    assert "notas.md" not in {
        nodo.metadata.get("file_name") for nodo in indice.docstore.docs.values()
    }, "La nota sigue en el almacén de documentos"


if __name__ == "__main__":
    comprobar()
    print("Práctica superada.")