from textwrap import shorten
from base import indice

motor = indice.as_query_engine(similarity_top_k=3)
respuesta = motor.query("¿Cuántos días tengo para devolver un producto?")
print("Respuesta:", respuesta.response)
for numero, fuente in enumerate(respuesta.source_nodes, start=1):
    print(f"[{numero}] {fuente.node.metadata['file_name']} (similitud {fuente.score:.2f})")
    print("    ", shorten(fuente.node.text, width=90, placeholder="..."))
