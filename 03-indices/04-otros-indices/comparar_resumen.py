from pathlib import Path
from textwrap import shorten
from llama_index.core import SimpleDirectoryReader, SummaryIndex, VectorStoreIndex
from llama_index.core.callbacks import CBEventType
from llama_index.core.node_parser import SentenceSplitter
from instrumentar import llama_debug, modelo_lenguaje
from modelos import configurar_embeddings

AQUI = Path(__file__).resolve().parent
DATOS = AQUI.parents[1] / "datos"

configurar_embeddings()
documentos = SimpleDirectoryReader(
    DATOS / "politicas", file_metadata=lambda p: {"file_name": Path(p).name}
).load_data()
divisor = SentenceSplitter(chunk_size=100, chunk_overlap=0)
nodos = divisor.get_nodes_from_documents(documentos, show_progress=False)
pregunta = "Resume la política de garantía de Brújula."
vectorial = VectorStoreIndex(nodos, show_progress=False)
coincidencias = vectorial.as_retriever(similarity_top_k=3).retrieve(pregunta)
print(f"Vectorial: {len(coincidencias)} de {len(nodos)} nodos")
for numero, item in enumerate(coincidencias, 1):
    texto = shorten(" ".join(item.node.text.split()), width=62, placeholder="...")
    print(f"  {numero}. {item.node.metadata['file_name']}: {texto}")
llamadas_antes = llama_debug.get_event_time_info(CBEventType.LLM).total_count
respuesta_vectorial = vectorial.as_query_engine(
    similarity_top_k=3, response_mode="compact"
).query(pregunta)
texto_vectorial = shorten(
    str(respuesta_vectorial).replace("**", ""), width=65, placeholder="..."
)
print("Síntesis vectorial:", texto_vectorial)
llamadas_vectorial = (
    llama_debug.get_event_time_info(CBEventType.LLM).total_count - llamadas_antes
)
resumen = SummaryIndex(nodos)
todos = resumen.as_retriever().retrieve(pregunta)
caracteres = sum(len(item.node.text) for item in todos)
print(f"Resumen entrega: {len(todos)} nodos, {caracteres} caracteres")
llamadas_antes = llama_debug.get_event_time_info(CBEventType.LLM).total_count
respuesta = resumen.as_query_engine(response_mode="compact").query(pregunta)
texto = shorten(str(respuesta).replace("**", ""), width=65, placeholder="...")
print("Síntesis:", texto)
llamadas_resumen = (
    llama_debug.get_event_time_info(CBEventType.LLM).total_count - llamadas_antes
)
print(
    f"Llamadas: vectorial {llamadas_vectorial} | resumen {llamadas_resumen}"
)
