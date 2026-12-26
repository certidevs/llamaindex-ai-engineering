from base import indice, nodos
from llama_index.core.retrievers import VectorIndexRetriever
from llama_index.core.retrievers.fusion_retriever import QueryFusionRetriever
from llama_index.retrievers.bm25 import BM25Retriever

vectorial = VectorIndexRetriever(index=indice, similarity_top_k=3)
bm25 = BM25Retriever.from_defaults(nodes=nodos, similarity_top_k=3)
fusion = QueryFusionRetriever(
    retrievers=[vectorial, bm25],
    similarity_top_k=3,
    num_queries=1,
    use_async=False,
    mode="reciprocal_rerank",
)
pregunta = "¿Las botas Teide admiten crampones?"
for nombre, recuperador in (("Vectorial", vectorial), ("BM25", bm25)):
    resultados = recuperador.retrieve(pregunta)
    print(nombre, "antes de fusionar:")
    for numero, nodo in enumerate(resultados, start=1):
        print(numero, nodo.node.text.splitlines()[0])
print("Fusión:")
for numero, nodo in enumerate(
    fusion.retrieve(pregunta), start=1
):
    print(numero, nodo.node.text.splitlines()[0])
