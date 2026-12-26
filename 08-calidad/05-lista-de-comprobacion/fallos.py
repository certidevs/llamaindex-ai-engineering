from pathlib import Path

from llama_index.core import SimpleDirectoryReader, VectorStoreIndex

from casos import CASOS
from modelos import configurar_embeddings

AQUI = Path(__file__).resolve().parent
DATOS = AQUI.parents[1] / "datos"

configurar_embeddings()
documentos = SimpleDirectoryReader(str(DATOS / "politicas")).load_data()
indice = VectorStoreIndex.from_documents(documentos)

for top_k in (3, 4):
    buscador = indice.as_retriever(similarity_top_k=top_k)
    fallos = []
    for pregunta, esperado in CASOS:
        traidos = [r.node.metadata["file_name"] for r in buscador.retrieve(pregunta)]
        if esperado and esperado not in traidos:
            fallos.append((pregunta, esperado, traidos))
    print(f"top_k={top_k}: {len(fallos)} sin su documento")
    for pregunta, esperado, traidos in fallos:
        print(f"  {pregunta}")
        print(f"  falta {esperado}, llegan {', '.join(traidos)}")
