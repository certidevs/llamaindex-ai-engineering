"""Práctica 2. La primera consulta, sin gastar saldo.

Monta un índice, pregúntale a un modelo de mentira y comprueba la respuesta y sus fuentes.
Sirve para repetir la lección todas las veces que quieras: aquí no se llama a nadie.

Resuélvela y ejecútala desde la raíz del repositorio:

    uv run python 01-fundamentos/practicas/practica_2.py

Termina en `comprobar()`, que falla mientras quede alguna función sin resolver.
"""

from pathlib import Path

from llama_index.core import Document, Settings, VectorStoreIndex
from llama_index.core.embeddings import MockEmbedding
from llama_index.core.llms import (
    CompletionResponse,
    CompletionResponseGen,
    CustomLLM,
    LLMMetadata,
)
from llama_index.core.node_parser import SentenceSplitter


class ModeloFalso(CustomLLM):
    """Un modelo escrito a mano: graba el prompt y responde siempre lo mismo."""

    respuesta: str = "La recogida de una devolución cuesta 4,95 €."
    vistas: int = 0
    ultimo_prompt: str = ""

    @property
    def metadata(self) -> LLMMetadata:
        return LLMMetadata(context_window=8192, num_output=512)

    def complete(self, prompt, **kwargs) -> CompletionResponse:
        self.vistas += 1
        self.ultimo_prompt = str(prompt)
        return CompletionResponse(text=self.respuesta)

    def stream_complete(self, prompt, **kwargs) -> CompletionResponseGen:
        self.vistas += 1
        self.ultimo_prompt = str(prompt)
        yield CompletionResponse(text=self.respuesta, delta=self.respuesta)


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


def montar(documentos, tamano=120):
    """Devuelve un índice vectorial con esos documentos y embeddings de mentira."""
    # TODO: pon embeddings de prueba con Settings.embed_model = MockEmbedding(embed_dim=16),
    # trocea los documentos con SentenceSplitter(chunk_size=tamano, chunk_overlap=0) y
    # devuelve VectorStoreIndex(nodos, show_progress=False).
    raise NotImplementedError("Pendiente: monta el índice en montar()")


def consultar(indice, modelo, pregunta, fragmentos=2):
    """Devuelve la respuesta del motor de consulta y sus nodos de origen."""
    # TODO: pide a indice.as_query_engine(similarity_top_k=fragmentos, llm=modelo) la
    # pregunta y devuelve lo que conteste.
    raise NotImplementedError("Pendiente: consulta en consultar()")


def fuentes(respuesta):
    """Devuelve el nombre del fichero de cada nodo que ha sustentado la respuesta."""
    # TODO: recorre respuesta.source_nodes y devuelve la lista de file_name.
    raise NotImplementedError("Pendiente: saca las fuentes en fuentes()")


def comprobar() -> None:
    modelo = ModeloFalso()
    indice = montar(documentos())
    assert indice.index_struct.nodes_dict, "El índice se ha quedado sin nodos"

    respuesta = consultar(indice, modelo, "¿Cuánto cuesta devolver unas botas?")
    assert modelo.vistas == 1, f"El modelo debería haberse llamado una vez, se llamó {modelo.vistas}"
    assert str(respuesta).strip(), "La respuesta está vacía"

    nombres = fuentes(respuesta)
    assert len(nombres) == 2, f"Se pidieron 2 fragmentos y han vuelto {len(nombres)}"
    assert all(nombre.endswith(".md") for nombre in nombres), (
        "Cada fuente necesita su file_name para poder citarla"
    )
    assert len({fuente.node_id for fuente in respuesta.source_nodes}) == len(
        respuesta.source_nodes
    ), "El mismo nodo ha vuelto dos veces"

    assert "botas" in modelo.ultimo_prompt, (
        "El prompt no lleva la pregunta: revisa cómo montas el motor"
    )

    otra = consultar(indice, ModeloFalso(), "¿Cuánto cuesta devolver?", fragmentos=1)
    assert len(fuentes(otra)) == 1, "Con similarity_top_k=1 debería volver un solo fragmento"


if __name__ == "__main__":
    comprobar()
    print("Práctica superada.")