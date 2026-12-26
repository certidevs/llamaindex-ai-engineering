from base import indice

motor = indice.as_query_engine(similarity_top_k=3)
respuesta = motor.query("¿Cuántos días tengo para devolver un producto?")


def sostiene(fuente, claves):
    texto = fuente.node.text.lower()
    return all(clave.lower() in texto for clave in claves)


for numero, fuente in enumerate(respuesta.source_nodes, start=1):
    nombre = fuente.node.metadata["file_name"]
    print(numero, sostiene(fuente, ["30 días naturales"]), nombre)
apoyada = any(
    sostiene(fuente, ["30 días naturales"])
    for fuente in respuesta.source_nodes
)
print("respuesta apoyada en alguna fuente:", apoyada)
