from tempfile import TemporaryDirectory
from llama_index.core import Settings, StorageContext, load_index_from_storage
from llama_index.embeddings.fastembed import FastEmbedEmbedding
from base import indice
with TemporaryDirectory() as carpeta:
    indice.storage_context.persist(persist_dir=carpeta)
    Settings.embed_model = FastEmbedEmbedding(model_name="BAAI/bge-small-en-v1.5")
    contexto = StorageContext.from_defaults(persist_dir=carpeta)
    cargado = load_index_from_storage(contexto)
    pregunta = "¿Puedo anular un pedido que está en camino?"
    nodo = cargado.as_retriever(similarity_top_k=1).retrieve(pregunta)[0].node
    vector = Settings.embed_model.get_query_embedding(pregunta)
    print("Esperado: envios.md | Recuperado:", nodo.metadata["file_name"])
    print("Nota:", nodo.text.splitlines()[0], "| dimensión:", len(vector))
