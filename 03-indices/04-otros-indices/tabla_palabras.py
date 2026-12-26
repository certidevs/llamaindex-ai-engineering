from llama_index.core import Document, KeywordTableIndex, PromptTemplate
from llama_index.core.callbacks import CBEventType
from instrumentar import llama_debug, modelo_lenguaje
from textwrap import shorten

ficha = Document(
    text="Código de producto 101: Botas Aneto, categoría Calzado, precio 129,90 euros."
)
plantilla = PromptTemplate(
    "Extrae hasta {max_keywords} palabras clave. Conserva exactamente los códigos "
    "numéricos de producto, como 101. Omite palabras vacías.\n"
    "TEXTO:\n{text}\n\nDevuelve solo: KEYWORDS: termino1, termino2"
)
indice = KeywordTableIndex.from_documents(
    [ficha], llm=modelo_lenguaje, keyword_extract_template=plantilla, show_progress=False
)
ids = sorted(indice.index_struct.table["101"])
print("La clave 101 apunta a", len(ids), "nodo")
nodo = indice.storage_context.docstore.get_node(ids[0])
texto = shorten(" ".join(nodo.text.split()), width=54, placeholder="...")
print("Nota guardada:", texto)
coincidencias = indice.as_retriever(retriever_mode="simple").retrieve("101")
texto = shorten(" ".join(coincidencias[0].node.text.split()), width=54, placeholder="...")
print("Coincidencia exacta:", texto)
print(
    "Llamadas de generación:",
    llama_debug.get_event_time_info(CBEventType.LLM).total_count,
)
