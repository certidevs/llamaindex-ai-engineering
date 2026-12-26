from pathlib import Path
from llama_index.core import SimpleDirectoryReader, VectorStoreIndex
from modelos import configurar_embeddings

AQUI = Path(__file__).resolve().parent
DATOS = AQUI.parents[1] / "datos"

configurar_embeddings()
documentos = SimpleDirectoryReader(
    DATOS / "politicas", file_metadata=lambda ruta: {"file_name": Path(ruta).name}
).load_data()
respuesta = VectorStoreIndex.from_documents(documentos).as_query_engine().query(
    "¿Tenéis tienda física en Madrid?")
print("Respuesta:", respuesta)
print("Fuentes:", [f.node.metadata["file_name"] for f in respuesta.source_nodes])
