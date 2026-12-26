import statistics
import time
from textwrap import shorten
from base import indice
from llama_index.core.postprocessor import SentenceTransformerRerank
from llama_index.core.schema import QueryBundle


pregunta = "¿Las botas Teide admiten crampones?"
nodos = indice.as_retriever(similarity_top_k=5).retrieve(pregunta)


def resumen(nodo):
    texto = nodo.node.text.replace("\n", " ")
    if "Botas Teide:" in texto:
        texto = texto[texto.index("Botas Teide:"):]
    return shorten(texto, width=85, placeholder="...")


print("vectorial:")
for numero, nodo in enumerate(nodos, start=1):
    print(numero, resumen(nodo))
reordenador = SentenceTransformerRerank(
    model="cross-encoder/ms-marco-MiniLM-L-6-v2", top_n=5, device="cpu"
)
consulta = QueryBundle(query_str=pregunta)
reordenador.postprocess_nodes(nodos, query_bundle=consulta)
duraciones = []
for _ in range(3):
    inicio = time.perf_counter()
    reordenados = reordenador.postprocess_nodes(nodos, query_bundle=consulta)
    duraciones.append((time.perf_counter() - inicio) * 1000)
print(f"mediana de 3 ejecuciones: {statistics.median(duraciones):.0f} ms")
print("reordenado:")
for numero, nodo in enumerate(reordenados, start=1):
    print(numero, resumen(nodo))
