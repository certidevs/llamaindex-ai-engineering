"""Práctica 3. Cuánto cambia el número de fragmentos.

El tamaño del trozo y cuántos fragmentos se llevan al prompt son dos decisiones que cambian
lo que el modelo ve. Aquí se miden las dos, con embeddings de mentira y un modelo escrito a
mano, para que se puedan repetir sin gastar saldo.

Resuélvela y ejecútala desde la raíz del repositorio:

    uv run python 01-fundamentos/practicas/practica_3.py

Termina en `comprobar()`, que falla mientras quede alguna función sin resolver.
"""

from pathlib import Path

from llama_index.core import Document, Settings, VectorStoreIndex
from llama_index.core.embeddings import MockEmbedding
from llama_index.core.node_parser import SentenceSplitter


def datos() -> Path:
    for carpeta in Path(__file__).resolve().parents:
        if (carpeta / "datos" / "politicas").is_dir():
            return carpeta / "datos"
    raise FileNotFoundError("No hay datos: ejecuta antes uv run python datos/descargar.py")


def documentos():
    return [
        Document(text=ruta.read_text(encoding="utf-8"), metadata={"file_name": ruta.name})
        for ruta in sorted((datos() / "politicas").glob("*.md"))
    ]


def nodos(tamano):
    """Devuelve los nodos de las políticas con ese tamaño de trozo."""
    # TODO: trocea con SentenceSplitter(chunk_size=tamano, chunk_overlap=0) y
    # show_progress=False, y devuelve la lista.
    raise NotImplementedError("Pendiente: trocea en nodos()")


def indice_de(tamano):
    """Devuelve un índice con esos nodos y embeddings de prueba."""
    # TODO: pon Settings.embed_model = MockEmbedding(embed_dim=16), trocea con nodos(tamano)
    # y devuelve VectorStoreIndex(nodos, show_progress=False).
    raise NotImplementedError("Pendiente: monta el índice en indice_de()")


def fragmentos(indice, pregunta, cuantos):
    """Devuelve los ids de los `cuantos` nodos más cercanos a la pregunta."""
    # TODO: usa indice.as_retriever(similarity_top_k=cuantos).retrieve(pregunta) y devuelve
    # la lista de node_id, en el orden en que llegan.
    raise NotImplementedError("Pendiente: recupera en fragmentos()")


def comprobar() -> None:
    pequenos = nodos(80)
    grandes = nodos(400)
    assert len(pequenos) > len(grandes), (
        "Con trozos de 80 tokens deberían salir más nodos que con trozos de 400"
    )
    assert all(len(nodo.get_content()) for nodo in pequenos), "Han salido nodos vacíos"
    assert len(pequenos) < 200, "Más de 200 nodos para cuatro documentos: revisa el troceado"

    indice = indice_de(120)
    pregunta = "¿Cuánto tarda un envío a casa?"

    una = fragmentos(indice, pregunta, 1)
    assert len(una) == 1, f"Con similarity_top_k=1 deberían volver 1 fragmento, vuelven {len(una)}"

    tres = fragmentos(indice, pregunta, 3)
    assert len(tres) == 3, f"Con similarity_top_k=3 deberían volver 3 fragmentos, vuelven {len(tres)}"
    assert len(set(tres)) == 3, "El recuperador ha devuelto el mismo nodo dos veces"
    assert set(una) <= set(indice.index_struct.nodes_dict), (
        "Ha vuelto un nodo que no está en el índice"
    )

    otra = fragmentos(indice, "¿Qué pasa si el producto llega defectuoso?", 3)
    assert len(set(otra)) == 3, "La segunda pregunta también debería traer nodos distintos"
    for nodo_id in tres:
        assert nodo_id in indice.index_struct.nodes_dict, (
            f"Ha vuelto un nodo que no está en el índice: {nodo_id}"
        )


if __name__ == "__main__":
    comprobar()
    print("Práctica superada.")