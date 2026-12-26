# Un flujo que procesa documentos de principio a fin

`preparar_entrada.py` monta la carpeta `entrada/` con diez ficheros, dos de ellos con trampa, y
`mirar.py` prueba qué lee cada uno. `flujo_documentos.py` reparte, lee, etiqueta e indexa con huella
para no repetir lo que ya está; `procesar.py` lo ejecuta y anota en `revision.csv` lo que hay que
revisar. `dentro.py` mira el índice, `tiempos.py` compara indexar de uno en uno con hacerlo de cuatro
en cuatro y `cortar.py` cancela el flujo a mitad. Solo gastan saldo `procesar.py`, `tiempos.py` y
`cortar.py`, que etiquetan con el modelo.
