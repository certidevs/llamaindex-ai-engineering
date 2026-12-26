from pathlib import Path
from llama_index.core import SimpleDirectoryReader

def metadatos(ruta):
    return {"file_name": Path(ruta).name, "categoria": Path(ruta).parent.name}

documentos = SimpleDirectoryReader(
    "entrada", recursive=True, file_metadata=metadatos
).load_data()
for documento in documentos:
    print(documento.metadata["file_name"], documento.metadata["categoria"])
