from pathlib import Path

from llama_index.core import SimpleDirectoryReader
from llama_index.core.node_parser import SentenceSplitter

AQUI = Path(__file__).resolve().parent
DATOS = AQUI.parents[1] / "datos"

documentos = SimpleDirectoryReader(
    DATOS / "politicas",
    file_metadata=lambda ruta: {"file_name": Path(ruta).name},
).load_data()
devoluciones = next(d for d in documentos if d.metadata["file_name"] == "devoluciones.md")
sin_solape = SentenceSplitter(chunk_size=128, chunk_overlap=0).get_nodes_from_documents(
    [devoluciones], show_progress=False
)
con_solape = SentenceSplitter(chunk_size=128, chunk_overlap=40).get_nodes_from_documents(
    [devoluciones], show_progress=False
)
pares = [
    (anterior, siguiente)
    for anterior, siguiente in zip(con_solape, con_solape[1:])
    if "4,95 €" in anterior.text and "4,95 €" in siguiente.text
]
anterior, siguiente = pares[0]
print("Nodos sin solape:", len(sin_solape))
print("Nodos con 40 tokens:", len(con_solape))
print("Final del nodo anterior:", " ".join(anterior.text.split())[-100:])
print("Inicio del siguiente:", " ".join(siguiente.text.split())[:120])
