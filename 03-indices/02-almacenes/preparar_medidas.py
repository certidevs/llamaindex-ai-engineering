from pathlib import Path
from llama_index.core import StorageContext
from llama_index.core.schema import TextNode
from llama_index.core.storage.docstore import SimpleDocumentStore
from llama_index.core.vector_stores import SimpleVectorStore

vector = [0.1] * 384
for total in (1_000, 20_000):
    nodos = [TextNode(text=f"Trozo {i}", embedding=vector) for i in range(total)]
    documentos = SimpleDocumentStore()
    documentos.add_documents(nodos)
    vectores = SimpleVectorStore()
    vectores.add(nodos)
    contexto = StorageContext.from_defaults(docstore=documentos, vector_store=vectores)
    contexto.persist(persist_dir=str(Path("medidas") / str(total)))
