from base import indice

pregunta = "¿Cuántos años dura la garantía?"
for k in (1, 3, 5):
    print(f"similarity_top_k={k}")
    for nodo in indice.as_retriever(similarity_top_k=k).retrieve(pregunta):
        titulo = nodo.node.text.splitlines()[0]
        print(f"  {nodo.score:.2f} {titulo}")
