from pathlib import Path
from llama_index.core import SimpleDirectoryReader, VectorStoreIndex
from llama_index.core.node_parser import SentenceSplitter
from modelos import configurar_embeddings

AQUI = Path(__file__).resolve().parent
DATOS = AQUI.parents[1] / "datos"

configurar_embeddings()
CATEGORIAS = {
    "calzado.md": "calzado",
    "devoluciones.md": "postventa",
    "envios.md": "envios",
    "garantia.md": "garantia",
}


def metadatos(ruta):
    nombre = Path(ruta).name
    return {"file_name": nombre, "categoria": CATEGORIAS[nombre]}


documentos = SimpleDirectoryReader(
    DATOS / "politicas", file_metadata=metadatos
).load_data()
nodos = SentenceSplitter(chunk_size=100, chunk_overlap=0).get_nodes_from_documents(
    documentos, show_progress=False
)
indice = VectorStoreIndex(nodos, show_progress=False)
