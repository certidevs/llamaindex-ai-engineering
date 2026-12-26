from base import indice
from llama_index.core.postprocessor import SimilarityPostprocessor

for pregunta in (
    "¿Cuántos años dura la garantía?",
    "¿Las botas Teide admiten crampones?",
):
    nodos = indice.as_retriever(similarity_top_k=5).retrieve(pregunta)
    print(pregunta)
    for umbral in (0.3, 0.4, 0.5):
        queda = SimilarityPostprocessor(similarity_cutoff=umbral).postprocess_nodes(nodos)
        unidad = "nodo" if len(queda) == 1 else "nodos"
        print(f"  umbral {umbral}: {len(queda)} {unidad}")
