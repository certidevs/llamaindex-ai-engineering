from pathlib import Path
from llama_index.core import SimpleDirectoryReader
from llama_index.core.node_parser import SentenceSplitter

AQUI = Path(__file__).resolve().parent
DATOS = AQUI.parents[1] / "datos"

texto = next(
    d for d in SimpleDirectoryReader(
        DATOS / "politicas", file_metadata=lambda ruta: {"file_name": Path(ruta).name}
    ).load_data()
    if d.metadata["file_name"] == "devoluciones.md"
)
for tamano in (80, 120):
    nodos = SentenceSplitter(
        chunk_size=tamano, chunk_overlap=0
    ).get_nodes_from_documents([texto])
    tarifa = next(n for n in nodos if "4,95 €" in n.get_content())
    print(f"chunk_size={tamano}: {len(nodos)} nodos")
    print(tarifa.get_content().replace("\n", " "))
