"""Práctica 2 resuelta. La primera consulta, sin gastar saldo.

Es la solución de la práctica 2. Se ejecuta desde la raíz del repositorio:

    uv run python 01-fundamentos/practicas/soluciones/practica_2.py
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
    Settings.embed_model = MockEmbedding(embed_dim=16)
    nodos = SentenceSplitter(chunk_size=tamano, chunk_overlap=0).get_nodes_from_documents(
        documentos, show_progress=False
    )
    return VectorStoreIndex(nodos, show_progress=False)


def consultar(indice, modelo, pregunta, fragmentos=2):
    """Devuelve la respuesta del motor de consulta y sus nodos de origen."""
    motor = indice.as_query_engine(similarity_top_k=fragmentos, llm=modelo)
    return motor.query(pregunta)


def fuentes(respuesta):
    """Devuelve el nombre del fichero de cada nodo que ha sustentado la respuesta."""
    return [fuente.node.metadata["file_name"] for fuente in respuesta.source_nodes]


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
    assert ModeloFalso().ultimo_prompt == "", "Cada modelo falso graba su propio prompt"

    otra = consultar(indice, ModeloFalso(), "¿Cuánto cuesta devolver?", fragmentos=1)
    assert len(fuentes(otra)) == 1, "Con similarity_top_k=1 debería volver un solo fragmento"


if __name__ == "__main__":
    comprobar()
    print("Práctica superada.")