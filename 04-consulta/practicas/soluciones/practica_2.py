"""Práctica 2 resuelta. El prompt que recibe el modelo.

El modelo solo sabe lo que le mandas. Aquí se mira qué hay dentro del prompt en cada modo de
síntesis y se cambia la plantilla para que responda como se quiere, con un modelo de mentira
para no gastar saldo.

Es la solución de la práctica 2. Se ejecuta desde la raíz del repositorio:

    uv run python 04-consulta/practicas/soluciones/practica_2.py
"""

from pathlib import Path

from llama_index.core import Document, Settings, VectorStoreIndex, get_response_synthesizer
from llama_index.core.embeddings import MockEmbedding
from llama_index.core.llms import (
    CompletionResponse,
    CompletionResponseGen,
    CustomLLM,
    LLMMetadata,
)
from llama_index.core.node_parser import SentenceSplitter
from llama_index.core.prompts import PromptTemplate

PLANTILLA = PromptTemplate(
    "Responde en una sola frase y en español.\n"
    "Si el dato no está en el contexto, contesta: no consta en las políticas.\n"
    "Contexto:\n{context_str}\n\nPregunta: {query_str}\nRespuesta:"
)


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


def crear_indice():
    """Devuelve un índice con las políticas y un modelo de mentira en los ajustes."""
    Settings.embed_model = MockEmbedding(embed_dim=16)
    Settings.llm = ModeloFalso()
    documentos = [
        Document(text=ruta.read_text(encoding="utf-8"), metadata={"file_name": ruta.name})
        for ruta in sorted((datos() / "politicas").glob("*.md"))
    ]
    nodos = SentenceSplitter(chunk_size=120, chunk_overlap=0).get_nodes_from_documents(
        documentos, show_progress=False
    )
    return VectorStoreIndex(nodos, show_progress=False)


def motor(indice, modelo, plantilla=None, fragmentos=2):
    """Devuelve un motor de consulta con esa plantilla, o la que trae la biblioteca."""
    sintetizador = None
    if plantilla is not None:
        sintetizador = get_response_synthesizer(text_qa_template=plantilla, llm=modelo)
    return indice.as_query_engine(
        similarity_top_k=fragmentos, llm=modelo, response_synthesizer=sintetizador
    )


def comprobar() -> None:
    indice = crear_indice()
    assert indice.index_struct.nodes_dict, "El índice se ha quedado sin nodos"

    modelo = ModeloFalso()
    por_defecto = motor(indice, modelo)
    respuesta = por_defecto.query("¿Cuánto cuesta devolver unas botas?")
    assert modelo.vistas == 1, "Una pregunta debería hacer una llamada al modelo"
    assert str(respuesta).strip() == ModeloFalso().respuesta

    prompt = modelo.ultimo_prompt
    assert "devolver" in prompt, "El prompt no lleva la pregunta"
    assert "file_name" in prompt, (
        "El prompt no dice de qué fichero sale cada fragmento: se pierde la procedencia"
    )

    propio = ModeloFalso()
    con_plantilla = motor(indice, propio, plantilla=PLANTILLA)
    con_plantilla.query("¿Cuánto cuesta devolver unas botas?")
    assert "una sola frase" in propio.ultimo_prompt, (
        "La plantilla propia no ha llegado al modelo: revisa el sintetizador"
    )
    assert "no consta en las políticas" in propio.ultimo_prompt, (
        "Falta la instrucción de no inventar en la plantilla"
    )
    assert propio.ultimo_prompt != prompt, (
        "Con otra plantilla el prompt debería cambiar"
    )

    mas_fragmentos = ModeloFalso()
    motor(indice, mas_fragmentos, fragmentos=4).query("¿Qué cubre la garantía?")
    assert mas_fragmentos.vistas == 1, "Un motor de síntesis simple llama una vez al modelo"


if __name__ == "__main__":
    comprobar()
    print("Práctica superada.")