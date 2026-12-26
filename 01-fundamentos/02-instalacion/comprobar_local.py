from llama_index.core import Settings
from llama_index.embeddings.ollama import OllamaEmbedding
from llama_index.llms.ollama import Ollama

Settings.llm = Ollama(model="qwen3.5:4b", request_timeout=180.0)
Settings.embed_model = OllamaEmbedding(model_name="embeddinggemma:300m")
print("Modelo de lenguaje: qwen3.5:4b")
print(Settings.llm.complete("Responde solo con la palabra: listo").text)
print("Embedding: embeddinggemma:300m")
print(len(Settings.embed_model.get_text_embedding("Una bota de montaña")))
