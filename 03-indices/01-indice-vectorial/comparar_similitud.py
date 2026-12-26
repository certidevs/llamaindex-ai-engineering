from base import coseno, indice, modelo, nodos
pregunta = "¿Cuánto paga el cliente por devolver unas botas?"
vector_pregunta = modelo.get_query_embedding(pregunta)
resultados = indice.as_retriever(similarity_top_k=2).retrieve(pregunta)
for resultado in resultados:
    nodo = resultado.node
    parte = "coste" if "4,95 €" in nodo.text else "reembolso"
    print("Índice:", round(resultado.score, 4), parte)
for nodo in nodos:
    if nodo.metadata["file_name"] == "devoluciones.md" and (
        "4,95 €" in nodo.text or nodo.text.startswith("## Reembolso")
    ):
        vector = indice.vector_store._data.embedding_dict[nodo.node_id]
        parte = "coste" if "4,95 €" in nodo.text else "reembolso"
        print("A mano:", round(coseno(vector_pregunta, vector), 4), parte)
