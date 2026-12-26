import json
from pathlib import Path
from llama_index.core import StorageContext, load_index_from_storage
from modelo_config import modelo
from compatibilidad import comprobar_modelo

manifiesto = json.loads(Path("indice/manifiesto.json").read_text())
comprobar_modelo(manifiesto["modelo_embeddings"], modelo.model_name)
contexto = StorageContext.from_defaults(persist_dir="indice")
indice = load_index_from_storage(contexto, index_id="politicas")
resultado = indice.as_retriever(similarity_top_k=1).retrieve(
    "¿Qué plazo tiene la política de envíos?"
)[0]
print(f"Consulta: {resultado.node.metadata['file_name']}")
print(f"Preguntas: {modelo.consultas} | lotes: {modelo.lotes}")
