from base import indice
from llama_index.core.vector_stores import ExactMatchFilter, MetadataFilters

filtros = MetadataFilters(
    filters=[ExactMatchFilter(key="categoria", value="postventa")]
)
recuperador = indice.as_retriever(similarity_top_k=5, filters=filtros)
nodos = recuperador.retrieve("¿Cuántos años dura la garantía?")
categorias = sorted({nodo.node.metadata["categoria"] for nodo in nodos})
print("categorías:", ", ".join(categorias))
print("nodos:", len(nodos))
