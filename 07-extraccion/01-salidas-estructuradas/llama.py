from destinos import Envios, politica
from modelos import modelo_lenguaje

respuesta = modelo_lenguaje.as_structured_llm(Envios).complete(politica)
print(respuesta.text)
print(type(respuesta.raw).__name__)
for destino in respuesta.raw.destinos:
    print(destino.zona, destino.dias_max, destino.precio_euros)
