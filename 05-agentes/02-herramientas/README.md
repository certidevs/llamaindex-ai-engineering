# Herramientas propias y servidores MCP

`pedidos.py` y `pedidos_cliente.py` son las funciones de partida; `herramienta_propia.py` fija un
nombre y una descripción propios y `agente_indice.py`, con el índice de `base.py`, usa un motor de
consulta como herramienta; `servidor_mcp.py` y `agente_mcp.py` publican y consumen una herramienta
por MCP; `agente_error.py` enseña cómo el agente corrige un error que le devuelves con datos;
`cambios.py` y `agente_permiso.py` esperan la respuesta de una persona antes de cambiar datos;
`paquetes_google.py` lista las herramientas de un paquete ya hecho. De los ficheros que se
ejecutan, `herramienta_propia.py`, `servidor_mcp.py` y `paquetes_google.py` no llaman a la API; los
demás sí y gastan saldo. `pedidos.py`, `pedidos_cliente.py` y `base.py` solo preparan datos.
