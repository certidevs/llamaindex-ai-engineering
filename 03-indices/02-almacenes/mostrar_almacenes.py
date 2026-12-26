from llama_index.core import StorageContext, VectorStoreIndex
from almacenes_base import nodos

contexto = StorageContext.from_defaults()
indice = VectorStoreIndex(nodos, storage_context=contexto, show_progress=False)
indice.set_index_id("politicas")
nodo_id = next(iter(contexto.vector_store._data.embedding_dict))
print("Vector:", len(contexto.vector_store._data.embedding_dict[nodo_id]))
texto = contexto.docstore.get_node(nodo_id).text
print("Documento:", texto.splitlines()[0].removeprefix("# "))
print("Índice:", contexto.index_store.index_structs()[0].index_id)
