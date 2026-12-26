from pathlib import Path

from llama_index.core import SimpleDirectoryReader
from llama_index.core.node_parser import MarkdownNodeParser

AQUI = Path(__file__).resolve().parent
DATOS = AQUI.parents[1] / "datos"

documentos = SimpleDirectoryReader(
    DATOS / "politicas",
    file_metadata=lambda ruta: {"file_name": Path(ruta).name},
).load_data()
documento = next(d for d in documentos if d.metadata["file_name"] == "calzado.md")
nodos = MarkdownNodeParser().get_nodes_from_documents([documento], show_progress=False)
print("Nodos:", len(nodos))
for numero, nodo in enumerate(nodos, start=1):
    encabezado = next(
        (linea for linea in nodo.text.splitlines() if linea.startswith("#")), ""
    )
    print(f"{numero}. {encabezado}: {len(nodo.text)} caracteres")
