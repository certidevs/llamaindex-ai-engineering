from llama_index.core import Settings
from modelos import CACHE_EMBEDDINGS, configurar_embeddings
from contador import EmbeddingContador

modelo_base = configurar_embeddings()
modelo = EmbeddingContador(
    model_name=modelo_base.model_name, cache_dir=str(CACHE_EMBEDDINGS)
)
Settings.embed_model = modelo
