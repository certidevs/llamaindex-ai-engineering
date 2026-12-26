from llama_index.core import SimpleDirectoryReader
from llama_index.core.node_parser import SentenceSplitter
from modelos import configurar_embeddings
from pathlib import Path

AQUI = Path(__file__).resolve().parent
DATOS = AQUI.parents[1] / "datos"

modelo = configurar_embeddings()
documentos = SimpleDirectoryReader(
    DATOS / "politicas", file_metadata=lambda p: {"file_name": Path(p).name}
).load_data()
divisor = SentenceSplitter(chunk_size=100, chunk_overlap=0)
nodos = divisor.get_nodes_from_documents(documentos, show_progress=False)
