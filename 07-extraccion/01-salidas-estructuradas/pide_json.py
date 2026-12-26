import json

from destinos import politica
from modelos import modelo_lenguaje

pedido = f"""Devuelve en JSON los destinos de envío con su plazo y precio.

{politica}"""
for intento in range(1, 4):
    datos = json.loads(modelo_lenguaje.complete(pedido).text)
    print(f"Intento {intento}: la raíz es {type(datos).__name__}")
    print(json.dumps(datos, ensure_ascii=False)[:170])
