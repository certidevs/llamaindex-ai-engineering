# Salidas estructuradas

`destinos.py` declara la forma con Pydantic y carga la política de envíos. `pide_json.py` pide JSON
en la instrucción y mira qué devuelve; `forma.py` y `llama.py` pasan la forma en la petición y ven
el esquema que viaja; `falta.py` y `rango.py` enseñan qué pasa con un campo que no está en el texto
y con una regla de rango; `revisar.py` comprueba contra la política si los precios que devolvió el
modelo están de verdad en ella.

Todos llaman a la API y gastan saldo. `destinos.py` solo prepara el texto y la forma.
