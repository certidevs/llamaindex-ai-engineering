from pathlib import Path

from llama_index.core import SimpleDirectoryReader

AQUI = Path(__file__).resolve().parent

documentos = SimpleDirectoryReader(str(AQUI / "fichas")).load_data()
print(len(documentos), "documentos")
print(documentos[0].metadata["file_name"])
print(documentos[0].text)
