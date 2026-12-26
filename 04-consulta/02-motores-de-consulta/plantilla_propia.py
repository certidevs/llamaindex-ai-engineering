from base import indice
from llama_index.core import get_response_synthesizer
from llama_index.core.prompts import PromptTemplate

plantilla = PromptTemplate(
    "Responde en una frase breve y solo con el contexto.\n"
    "Si el dato no está, contesta: no consta en las políticas.\n"
    "Contexto:\n{context_str}\n\nPregunta: {query_str}\nRespuesta:"
)
motor = indice.as_query_engine(
    similarity_top_k=3,
    response_synthesizer=get_response_synthesizer(text_qa_template=plantilla),
)
print(motor.query("¿Cuántos días tengo para devolver un producto?").response)
print(motor.query("¿Tenéis tienda física en Madrid?").response)
