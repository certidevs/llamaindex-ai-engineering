from llama_index.core import Document
from base import indice
nota = Document(text="El cambio de talla de una mochila es gratuito.")
print("Nota:", nota.text)
antes = len(indice.vector_store._data.embedding_dict)
indice.insert(nota)
print("Antes:", antes, "| al añadir:", len(indice.vector_store._data.embedding_dict))
indice.delete_ref_doc(nota.id_, delete_from_docstore=True)
print("Al borrar:", len(indice.vector_store._data.embedding_dict))
