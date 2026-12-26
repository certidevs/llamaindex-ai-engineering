from textwrap import fill
from base import indice, nodos
from llama_index.core.schema import MetadataMode
nodo = next(n for n in nodos if "4,95 €" in n.text)
vector = indice.vector_store._data.embedding_dict[nodo.node_id]
print("Fuente:", nodo.metadata["file_name"], "| nodos:", len(nodos))
texto = nodo.get_content(metadata_mode=MetadataMode.EMBED)
for linea in texto.splitlines():
    print(fill(linea, width=72, subsequent_indent="  "))
print("Dimensión:", len(vector), "| primeros valores:", [round(v, 3) for v in vector[:4]])
