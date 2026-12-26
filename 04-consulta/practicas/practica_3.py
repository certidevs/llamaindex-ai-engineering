"""Práctica 3. Una cita que se puede comprobar.

Una respuesta con fuentes solo vale si el fragmento dice lo que la respuesta afirma. Aquí se
comprueba que cada cita se sostiene y que un posprocesador deja fuera lo que no pasa el corte.

Resuélvela y ejecútala desde la raíz del repositorio:

    uv run python 04-consulta/practicas/practica_3.py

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
    # TODO: pon Settings.embed_model = MockEmbedding(embed_dim=16), lee los .md de
    # datos() / "politicas" como Document con su file_name, trocea con
    # SentenceSplitter(chunk_size=120, chunk_overlap=0) y devuelve el VectorStoreIndex.
    raise NotImplementedError("Pendiente: crea el índice en crear_indice()")


def fragmentos(indice, pregunta, cuantos=4):
    """Devuelve los `cuantos` nodos más cercanos a la pregunta."""
    # TODO: usa el recuperador del índice y devuelve la lista de nodos.
    raise NotImplementedError("Pendiente: recupera en fragmentos()")


def fuentes_que_sostienen(nodos, frase):
    """Devuelve, sin repetir, el fichero de cada nodo que contiene la frase."""
    # TODO: mira el texto de cada nodo y devuelve la lista ordenada de file_name que
    # contienen la frase.
    raise NotImplementedError("Pendiente: comprueba en fuentes_que_sostienen()")


def responder_con_corte(indice, corte, cuantos=4):
    """Devuelve los nodos que el motor deja después de aplicar el corte de similitud."""
    # TODO: monta un motor de consulta con similarity_top_k=cuantos, con
    # ModeloFalso() como modelo y un posprocesador de similitud con ese corte; devuelve
    # los nodos de origen de la respuesta a la pregunta de la política de devoluciones.
    raise NotImplementedError("Pendiente: responde en responder_con_corte()")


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