import json
from pathlib import Path
from time import perf_counter
from llama_index.core import SimpleDirectoryReader, StorageContext, VectorStoreIndex
from llama_index.core.node_parser import SentenceSplitter
from modelo_config import modelo

AQUI = Path(__file__).resolve().parent
DATOS = AQUI.parents[1] / "datos"

inicio = perf_counter()
documentos = SimpleDirectoryReader(
    DATOS / "politicas", file_metadata=lambda p: {"file_name": Path(p).name}
).load_data()
divisor = SentenceSplitter(chunk_size=100, chunk_overlap=0)
nodos = divisor.get_nodes_from_documents(documentos, show_progress=False)
contexto = StorageContext.from_defaults()
indice = VectorStoreIndex(nodos, storage_context=contexto, show_progress=False)
indice.set_index_id("politicas")
contexto.persist(persist_dir="indice")
Path("indice/manifiesto.json").write_text(
    json.dumps({"modelo_embeddings": modelo.model_name})
)
print(json.dumps({
    "segundos": perf_counter() - inicio,
    "nodos": len(nodos),
    "lotes": modelo.lotes,
}))
