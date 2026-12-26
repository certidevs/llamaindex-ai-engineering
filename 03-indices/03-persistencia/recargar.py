import json
from pathlib import Path
from time import perf_counter
from llama_index.core import StorageContext, load_index_from_storage
from modelo_config import modelo
from compatibilidad import comprobar_modelo

inicio = perf_counter()
manifiesto = json.loads(Path("indice/manifiesto.json").read_text())
comprobar_modelo(manifiesto["modelo_embeddings"], modelo.model_name)
contexto = StorageContext.from_defaults(persist_dir="indice")
indice = load_index_from_storage(contexto, index_id="politicas")
print(json.dumps({
    "segundos": perf_counter() - inicio,
    "nodos": len(indice.index_struct.nodes_dict),
    "lotes": modelo.lotes,
}))
