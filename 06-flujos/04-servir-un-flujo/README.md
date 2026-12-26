# Ejecutar un flujo como servicio

`flujo_atencion.py` es el flujo que se publica y `servidor.py` lo sirve con el servidor oficial, que
trae una interfaz para depurar. `cliente.py` pide la respuesta de tres formas y `mezcla.py` enseña
por qué el estado va en `ctx.store` y no en un atributo del objeto. `api.py` pone delante claves, un
límite de peticiones por equipo y el cierre del listado; `probar_api.py` lo comprueba desde fuera.

Levanta antes `uv run python api.py` en una terminal (puerto 8090): `cliente.py` habla con el 8080,
que arranca con `uv run python servidor.py`, y `probar_api.py` con el 8090. Necesitan la clave en
`.env` y las dos claves de equipo; salvo `mezcla.py`, todos gastan saldo.
