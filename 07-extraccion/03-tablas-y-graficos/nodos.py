from pathlib import Path

from llama_index.core import Document
from llama_index.core.node_parser import MarkdownNodeParser, SentenceSplitter

AQUI = Path(__file__).resolve().parent

documento = Document(text=(AQUI / "existencias.md").read_text(encoding="utf-8"))
for analizador in (SentenceSplitter(chunk_size=100, chunk_overlap=0), MarkdownNodeParser()):
    nodos = analizador.get_nodes_from_documents([documento])
    print(f"{type(analizador).__name__}: {len(nodos)} nodos")
    for nodo in nodos:
        lineas = nodo.text.split("\n")
        filas = sum("|" in linea for linea in lineas)
        cabecera = "sí" if "| Producto" in nodo.text else "no"
        print(f"  {lineas[0][:30]!r}: {filas} líneas de tabla, cabecera: {cabecera}")
