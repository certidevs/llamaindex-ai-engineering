from math import sqrt
from pathlib import Path
from llama_index.core import SimpleDirectoryReader, VectorStoreIndex
from llama_index.core.node_parser import SentenceSplitter
from modelos import configurar_embeddings

AQUI = Path(__file__).resolve().parent
DATOS = AQUI.parents[1] / "datos"
modelo = configurar_embeddings()
documentos = SimpleDirectoryReader(
    DATOS / "politicas", file_metadata=lambda p: {"file_name": Path(p).name}
).load_data()
nodos = SentenceSplitter(chunk_size=100, chunk_overlap=0).get_nodes_from_documents(
    documentos, show_progress=False
)
indice = VectorStoreIndex(nodos, show_progress=False)
def coseno(a, b):
    producto = sum(x * y for x, y in zip(a, b))
    norma = sqrt(sum(x * x for x in a) * sum(y * y for y in b))
    return producto / norma
