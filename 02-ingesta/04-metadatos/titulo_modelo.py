from llama_index.core.callbacks import CallbackManager, TokenCountingHandler
from llama_index.core.extractors import TitleExtractor
from llama_index.core.node_parser import SentenceSplitter

from modelos import modelo_lenguaje
from versiones import cargar_documentos

documento = next(
    d for d in cargar_documentos()
    if d.metadata["tipo"] == "devoluciones" and d.metadata["vigente"] == "sí"
)
nodos = SentenceSplitter(chunk_size=128, chunk_overlap=20).get_nodes_from_documents(
    [documento], show_progress=False
)
contador = TokenCountingHandler()
modelo_lenguaje.callback_manager = CallbackManager([contador])
enriquecidos = TitleExtractor(
    llm=modelo_lenguaje, nodes=1, show_progress=False
)(nodos)
entrada = contador.prompt_llm_token_count
salida = contador.completion_llm_token_count
coste = (entrada * 0.10 + salida * 0.50) / 1_000_000
print("Título:", enriquecidos[0].metadata["document_title"])
print("Llamadas:", len(contador.llm_token_counts))
print("Tokens de entrada:", entrada)
print("Tokens de salida:", salida)
print(f"Coste estimado: ${coste:.8f}")
