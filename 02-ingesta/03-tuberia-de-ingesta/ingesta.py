from pathlib import Path

from llama_index.core import Settings
from llama_index.core.ingestion import IngestionPipeline
from llama_index.core.node_parser import SentenceSplitter
from llama_index.core.schema import TransformComponent
from llama_index.core.storage.docstore import SimpleDocumentStore

from fichas import cargar_fichas
from modelos import configurar_embeddings

CACHE = Path("cache_ingesta")


class MarcaProceso(TransformComponent):
    def __call__(self, nodes, **kwargs):
        for nodo in nodes:
            nodo.metadata["proceso"] = "ingesta"
        return nodes


def crear_tuberia():
    configurar_embeddings()
    return IngestionPipeline(
        transformations=[
            SentenceSplitter(chunk_size=128, chunk_overlap=20),
            MarcaProceso(),
            Settings.embed_model,
        ],
        docstore=SimpleDocumentStore(),
        docstore_strategy="duplicates_only",
    )


def ejecutar(fichas=None):
    tuberia = crear_tuberia()
    if CACHE.exists():
        tuberia.load(str(CACHE))
    documentos = fichas if fichas is not None else cargar_fichas()
    nodos = tuberia.run(documents=documentos)
    tuberia.persist(str(CACHE))
    return tuberia, nodos
