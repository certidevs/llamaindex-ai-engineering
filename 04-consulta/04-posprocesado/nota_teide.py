from base import indice
from llama_index.core.postprocessor import SimilarityPostprocessor

pregunta = "¿Las botas Teide admiten crampones?"
nodos = indice.as_retriever(similarity_top_k=5).retrieve(pregunta)
teide = next(nodo for nodo in nodos if "Teide:" in nodo.node.text)
filtro = SimilarityPostprocessor(similarity_cutoff=0.5)
print(f"Teide: {teide.score:.2f}")
print("pasa el corte 0.5:", bool(filtro.postprocess_nodes([teide])))
