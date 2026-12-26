import csv
from pathlib import Path
from llama_index.core import (
    Document,
    SimpleDirectoryReader,
    StorageContext,
    VectorStoreIndex,
    load_index_from_storage,
)
from llama_index.core.node_parser import SentenceSplitter
from modelo_config import modelo

AQUI = Path(__file__).resolve().parent
DATOS = AQUI.parents[1] / "datos"

politicas = SimpleDirectoryReader(DATOS / "politicas").load_data()
with Path(DATOS / "productos.csv").open(encoding="utf-8", newline="") as fichero:
    filas = list(csv.DictReader(fichero))
catalogo = Document(
    text="\n".join(
        f"Código {fila['producto_id']}: {fila['producto']}" for fila in filas
    )
)
divisor = SentenceSplitter(chunk_size=100, chunk_overlap=0)
nodos_politicas = divisor.get_nodes_from_documents(politicas, show_progress=False)
nodos_productos = divisor.get_nodes_from_documents([catalogo], show_progress=False)
contexto = StorageContext.from_defaults()
indice_politicas = VectorStoreIndex(
    nodos_politicas, storage_context=contexto, show_progress=False
)
indice_politicas.set_index_id("politicas")
indice_productos = VectorStoreIndex(
    nodos_productos, storage_context=contexto, show_progress=False
)
indice_productos.set_index_id("productos")
contexto.persist(persist_dir="indices")
recargado = StorageContext.from_defaults(persist_dir="indices")
ids = sorted(estructura.index_id for estructura in recargado.index_store.index_structs())
print("IDs:", ids)
print("Cargado:", load_index_from_storage(recargado, index_id="productos").index_id)
