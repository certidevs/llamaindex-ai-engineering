from base import indice, nodos
from llama_index.retrievers.bm25 import BM25Retriever

pregunta = "¿Las botas Teide admiten crampones?"
print("Pregunta:", pregunta)
vector = indice.as_retriever(similarity_top_k=1).retrieve(pregunta)
print(f"Vectorial: similitud {vector[0].score:.2f}")
print(vector[0].node.text)
palabras = BM25Retriever.from_defaults(nodes=nodos, similarity_top_k=1)
resultado = palabras.retrieve(pregunta)
print(f"Palabras: BM25 {resultado[0].score:.2f}")
print(resultado[0].node.text)
