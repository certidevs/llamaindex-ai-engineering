from base import indice

motor = indice.as_query_engine(similarity_top_k=3)
respuesta = motor.query("¿Cuántos días tengo para devolver un producto?")
print("Respuesta:", respuesta.response)
frase = "30 días naturales"
for numero, fuente in enumerate(respuesta.source_nodes, start=1):
    if frase.lower() in fuente.node.text.lower():
        print(f"Fuente [{numero}] {fuente.node.metadata['file_name']}:")
        for linea in fuente.node.text.splitlines():
            prefijo = ">> " if frase.lower() in linea.lower() else "   "
            print(prefijo, linea)
        break
