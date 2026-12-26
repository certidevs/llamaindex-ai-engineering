from pathlib import Path
from llama_index.core import SimpleDirectoryReader, VectorStoreIndex
from modelos import configurar_embeddings

AQUI = Path(__file__).resolve().parent
DATOS = AQUI.parents[1] / "datos"

configurar_embeddings()
documentos = SimpleDirectoryReader(
    DATOS / "politicas", file_metadata=lambda ruta: {"file_name": Path(ruta).name}
).load_data()
indice = VectorStoreIndex.from_documents(documentos)
chat = indice.as_chat_engine(chat_mode="condense_question")
print("1.", chat.chat("¿Cuánto cuesta devolver unas botas?"))
print("2.", chat.chat("¿Y si solo cambio la talla?"))
