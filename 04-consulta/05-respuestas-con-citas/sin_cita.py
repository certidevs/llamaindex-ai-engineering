from base import indice

motor = indice.as_query_engine(similarity_top_k=3)
respuesta = motor.query("¿Tenéis tienda física en Madrid?")
print("Respuesta:", respuesta.response)
for numero, fuente in enumerate(respuesta.source_nodes, start=1):
    print(
        f"Fuente [{numero}] {fuente.node.metadata['file_name']}: "
        f"similitud {fuente.score:.3f}"
    )
apoya = any(
    "tienda física" in fuente.node.text.lower()
    for fuente in respuesta.source_nodes
)
print("apoya 'tienda física':", apoya)
