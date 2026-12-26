import logging
import os
import warnings
from pathlib import Path

from dotenv import load_dotenv
from llama_index.core import Settings
from llama_index.embeddings.fastembed import FastEmbedEmbedding
from llama_index.llms.openai import OpenAIResponses

load_dotenv()
logging.basicConfig(level=logging.WARNING)  # solo avisos y errores en la salida
logging.disable(logging.INFO)  # tampoco los de librerías que fijan su propio nivel
CACHE_EMBEDDINGS = Path.home() / ".cache" / "llamaindex" / "embeddings"
modelo_lenguaje = OpenAIResponses(
    model="gpt-6-luna",
    reasoning_options={"effort": "none"},
    max_output_tokens=600,
    instructions=(
        "Responde en español y con frases breves. Usa solo la información disponible. "
        "Si falta un dato, dilo sin inventarlo."
    ),
)
Settings.llm = modelo_lenguaje


def configurar_embeddings(mostrar_descarga: bool = False):
    if not mostrar_descarga:
        os.environ["HF_HUB_DISABLE_PROGRESS_BARS"] = "1"
    import fastembed

    logging.getLogger("huggingface_hub").setLevel(logging.ERROR)
    warnings.filterwarnings(
        "ignore", message="Cannot enable progress bars", category=UserWarning
    )
    Settings.embed_model = FastEmbedEmbedding(
        model_name="sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2",
        cache_dir=str(CACHE_EMBEDDINGS),
    )
    return Settings.embed_model
