from modelos import modelo_lenguaje

respuesta = modelo_lenguaje.complete("Responde solo con la palabra: listo")
print(respuesta.text)
