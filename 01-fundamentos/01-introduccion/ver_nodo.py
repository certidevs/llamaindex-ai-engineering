from llama_index.core.node_parser import SentenceSplitter
from cargar_politicas import cargar_politicas

nodos = SentenceSplitter(chunk_size=160, chunk_overlap=0).get_nodes_from_documents(
    cargar_politicas()
)
nodo = next(n for n in nodos if "4,95 €" in n.get_content())
print(nodo.metadata)
print(nodo.get_content())
