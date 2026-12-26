from qdrant_client import QdrantClient
from llama_index.core import StorageContext, VectorStoreIndex
from llama_index.vector_stores.qdrant import QdrantVectorStore
from almacenes_base import nodos

cliente = QdrantClient(path="qdrant-local")
almacen = QdrantVectorStore(
    client=cliente, collection_name="politicas", index_doc_id=False
)
contexto = StorageContext.from_defaults(vector_store=almacen)
indice = VectorStoreIndex(nodos, storage_context=contexto, show_progress=False)
