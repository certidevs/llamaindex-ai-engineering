from llama_index.core import StorageContext, VectorStoreIndex
from almacenes_base import nodos

contexto = StorageContext.from_defaults()
indice = VectorStoreIndex(nodos, storage_context=contexto, show_progress=False)
indice.set_index_id("politicas")
contexto.persist(persist_dir="almacen")
print(f"Guardados {len(nodos)} nodos en almacen/")
