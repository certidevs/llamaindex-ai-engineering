from pathlib import Path
from llama_index.core import SimpleDirectoryReader, TreeIndex
from llama_index.core.callbacks import CBEventType
from llama_index.core.node_parser import SentenceSplitter
from instrumentar import llama_debug, modelo_lenguaje
from modelos import configurar_embeddings

AQUI = Path(__file__).resolve().parent
DATOS = AQUI.parents[1] / "datos"

configurar_embeddings()
documentos = SimpleDirectoryReader(
    DATOS / "politicas", file_metadata=lambda p: {"file_name": Path(p).name}
).load_data()
divisor = SentenceSplitter(chunk_size=100, chunk_overlap=0)
nodos = divisor.get_nodes_from_documents(documentos, show_progress=False)
arbol = TreeIndex(nodos, num_children=10, show_progress=False)
estructura = arbol.index_struct
resumenes = sum(bool(hijos) for hijos in estructura.node_id_to_children_ids.values())
print("Nodos hoja:", len(nodos), "| nodos de resumen:", resumenes)
raices = list(estructura.root_nodes.values())
hojas_por_raiz = sorted(
    len(estructura.node_id_to_children_ids[raiz]) for raiz in raices
)
print("Hojas por raíz:", hojas_por_raiz)
print(
    "Llamadas de generación:",
    llama_debug.get_event_time_info(CBEventType.LLM).total_count,
)
