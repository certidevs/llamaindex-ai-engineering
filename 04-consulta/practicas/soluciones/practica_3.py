"""Práctica 3 resuelta. Una cita que se puede comprobar.

Una respuesta con fuentes solo vale si el fragmento dice lo que la respuesta afirma. Aquí se
comprueba que cada cita se sostiene y que un posprocesador deja fuera lo que no pasa el corte.

Es la solución de la práctica 3. Se ejecuta desde la raíz del repositorio:

    uv run python 04-consulta/practicas/soluciones/practica_3.py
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
from llama_index.core.postprocessor import SimilarityPostprocessor

FRASE = "30 días naturales"


class ModeloFalso(CustomLLM):
    """Un modelo escrito a mano: responde siempre lo mismo."""

    respuesta: str = f"El plazo es de {FRASE} desde la entrega."

    @property
    def metadata(self) -> LLMMetadata:
        return LLMMetadata(context_window=8192, num_output=512)

    def complete(self, prompt, **kwargs) -> CompletionResponse:
        return CompletionResponse(text=self.respuesta)

    def stream_complete(self, prompt, **kwargs) -> CompletionResponseGen:
        yield CompletionResponse(text=self.respuesta, delta=self.respuesta)


def datos() -> Path:
    for carpeta in Path(__file__).resolve().parents:
        if (carpeta / "datos" / "politicas").is_dir():
            return carpeta / "datos"
    raise FileNotFoundError("No hay datos: ejecuta antes uv run python datos/descargar.py")


def crear_indice():
    """Devuelve un índice con las políticas, con su `file_name` en los metadatos."""
    Settings.embed_model = MockEmbedding(embed_dim=16)
    documentos = [
        Document(text=ruta.read_text(encoding="utf-8"), metadata={"file_name": ruta.name})
        for ruta in sorted((datos() / "politicas").glob("*.md"))
    ]
    nodos = SentenceSplitter(chunk_size=120, chunk_overlap=0).get_nodes_from_documents(
        documentos, show_progress=False
    )
    return VectorStoreIndex(nodos, show_progress=False)


def fragmentos(indice, pregunta, cuantos=4):
    """Devuelve los `cuantos` nodos más cercanos a la pregunta."""
    recuperador = indice.as_retriever(similarity_top_k=cuantos)
    return [fuente.node for fuente in recuperador.retrieve(pregunta)]


def fuentes_que_sostienen(nodos, frase):
    """Devuelve, sin repetir, el fichero de cada nodo que contiene la frase."""
    nombres = {
        nodo.metadata["file_name"] for nodo in nodos if frase in nodo.get_content()
    }
    return sorted(nombres)


def responder_con_corte(indice, corte, cuantos=4):
    """Devuelve los nodos que el motor deja después de aplicar el corte de similitud."""
    motor = indice.as_query_engine(
        similarity_top_k=cuantos,
        llm=ModeloFalso(),
        node_postprocessors=[SimilarityPostprocessor(similarity_cutoff=corte)],
    )
    respuesta = motor.query("¿Cuánto tiempo tengo para devolver un producto?")
    return [fuente.node for fuente in respuesta.source_nodes]


def comprobar() -> None:
    indice = crear_indice()
    pregunta = "¿Cuánto tiempo tengo para devolver un producto?"

    encontrados = fragmentos(indice, pregunta, cuantos=4)
    assert len(encontrados) == 4, f"Deberían volver 4 fragmentos, vuelven {len(encontrados)}"

    sostienen = fuentes_que_sostienen(encontrados, FRASE)
    assert sostienen == sorted(set(sostienen)), "La lista debería venir ordenada y sin repetir"
    esperadas = sorted(
        {
            nodo.metadata["file_name"]
            for nodo in encontrados
            if FRASE in nodo.get_content()
        }
    )
    assert sostienen == esperadas, (
        "La lista debería traer exactamente los ficheros cuyos fragmentos dicen la frase"
    )

    assert fuentes_que_sostienen(encontrados, "un dato que no está escrito") == [], (
        "Una frase que no está en ningún fragmento no debería dar fuentes"
    )
    assert fuentes_que_sostienen(fragmentos(indice, pregunta, cuantos=50), FRASE) == [
        "devoluciones.md"
    ], "El plazo de 30 días naturales solo está en la política de devoluciones"

    assert len(responder_con_corte(indice, corte=0.0)) == 4, (
        "Con un corte de 0,0 pasan todos los fragmentos recuperados"
    )
    assert responder_con_corte(indice, corte=1.1) == [], (
        "Con un corte por encima de la similitud máxima no debería pasar ningún fragmento"
    )


if __name__ == "__main__":
    comprobar()
    print("Práctica superada.")