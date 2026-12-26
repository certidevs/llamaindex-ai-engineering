import csv
from pathlib import Path

from llama_index.core import Document, SimpleDirectoryReader, VectorStoreIndex
from llama_index.core.node_parser import SentenceSplitter

from modelos import configurar_embeddings

AQUI = Path(__file__).resolve().parent
DATOS = AQUI.parents[1] / "datos"

configurar_embeddings()
divisor = SentenceSplitter(chunk_size=100, chunk_overlap=0)
documentos = SimpleDirectoryReader(DATOS / "politicas").load_data()
indice_politicas = VectorStoreIndex(divisor.get_nodes_from_documents(documentos))

with (DATOS / "productos.csv").open(encoding="utf-8", newline="") as fichero:
    fichas = [
        Document(
            text=f"{fila['producto']}, categoría {fila['categoria']}, "
            f"precio {fila['precio']} euros."
        )
        for fila in csv.DictReader(fichero)
    ]
indice_productos = VectorStoreIndex.from_documents(fichas)
