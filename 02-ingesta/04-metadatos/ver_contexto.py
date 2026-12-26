from llama_index.core.node_parser import SentenceSplitter
from llama_index.core.schema import MetadataMode

from versiones import cargar_documentos

documento = next(
    d for d in cargar_documentos()
    if d.metadata["tipo"] == "devoluciones" and d.metadata["vigente"] == "sí"
)
documento.excluded_embed_metadata_keys = ["fecha_vigencia"]
documento.excluded_llm_metadata_keys = ["categoria"]
nodo = SentenceSplitter(chunk_size=128, chunk_overlap=0).get_nodes_from_documents(
    [documento], show_progress=False
)[0]
print("--- EMBED: texto para el vector ---")
print(nodo.get_content(metadata_mode=MetadataMode.EMBED))
print("--- LLM: contexto para redactar ---")
print(nodo.get_content(metadata_mode=MetadataMode.LLM))
