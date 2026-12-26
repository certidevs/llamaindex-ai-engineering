from pathlib import Path
from crear_qdrant import cliente, indice

resultado = indice.as_retriever(similarity_top_k=1).retrieve(
    "¿Qué cubre la garantía?"
)[0]
print("Fuente:", resultado.node.metadata["file_name"])
cliente.close()
print("Carpeta local:", Path("qdrant-local").exists())
