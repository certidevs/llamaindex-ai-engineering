from dotenv import load_dotenv
from llama_index.core import Settings, VectorStoreIndex
from llama_index.embeddings.fastembed import FastEmbedEmbedding
from llama_index.llms.openai import OpenAIResponses
from cargar_politicas import cargar_politicas

load_dotenv()
Settings.llm = OpenAIResponses(
    model="gpt-6-luna",
    instructions=(
        "Responde en español y con frases breves, sin punto y coma. "
        "Usa el contexto proporcionado. Si falta un dato, dilo sin inventarlo."
    ),
)
Settings.embed_model = FastEmbedEmbedding(
    model_name="sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2")
indice = VectorStoreIndex.from_documents(cargar_politicas())
respuesta = indice.as_query_engine(similarity_top_k=1).query(
    "¿Cuánto cuesta devolver si no es un cambio de talla?")
print(respuesta)
print([f.node.metadata["file_name"] for f in respuesta.source_nodes])
