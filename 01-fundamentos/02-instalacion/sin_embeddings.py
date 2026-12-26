import os

from llama_index.core import Document, VectorStoreIndex

os.environ.pop("OPENAI_API_KEY", None)
try:
    VectorStoreIndex.from_documents([Document(text="Una bota de montaña")])
except Exception as error:
    print(f"{type(error).__name__}: {error}")
