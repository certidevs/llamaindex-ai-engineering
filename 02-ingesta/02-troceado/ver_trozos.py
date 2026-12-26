from pathlib import Path

from rich.console import Console
from rich.table import Table
from llama_index.core import SimpleDirectoryReader
from llama_index.core.node_parser import SentenceSplitter

AQUI = Path(__file__).resolve().parent
DATOS = AQUI.parents[1] / "datos"

documentos = SimpleDirectoryReader(
    DATOS / "politicas",
    file_metadata=lambda ruta: {"file_name": Path(ruta).name},
).load_data()
nodos = SentenceSplitter(chunk_size=128, chunk_overlap=0).get_nodes_from_documents(
    documentos, show_progress=False
)
tabla = Table("N.º", "Fichero", "Caracteres", "Inicio del texto")
for numero, nodo in enumerate(nodos, start=1):
    tabla.add_row(
        str(numero),
        nodo.metadata["file_name"],
        str(len(nodo.text)),
        " ".join(nodo.text.split())[:38],
    )
Console(width=104).print(tabla)
