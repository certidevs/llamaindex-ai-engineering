# Estado, ramas y bucles

`base.py` valora los fragmentos de la búsqueda y reescribe la consulta cuando falta algo. `ramas.py`
los convierte en un flujo con estado compartido, dos ramas y un tope de reintentos; `probar_decidir.py`
ejecuta el paso `decidir` a mano, sin modelo, y `bucle.py` deja el tope alto para ver qué pasa cuando
el reintento no termina. `mal_escrito.py` compara escribir mal un campo del estado con leer otro que
no existe. Todos importan `modelos.py`, pero solo `base.py` y `ramas.py` hacen llamadas y gastan saldo.
