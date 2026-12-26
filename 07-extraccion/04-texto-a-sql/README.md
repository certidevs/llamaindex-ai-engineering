# Consultar bases de datos en lenguaje natural

`crear_base.py` monta `brujula.db` con los pedidos y las líneas de pedido. `preguntar.py` consulta
con solo el esquema; `ayuda.py` añade la descripción de la tabla y los ejemplos de consulta;
`diez.py` compara las dos versiones con diez preguntas cuya respuesta está en los CSV; `seguro.py`
muestra por qué la base se abre en solo lectura; `ayer.py` pregunta por una fecha que la tabla no
guarda.

Todos llaman a la API y gastan saldo, salvo `crear_base.py`, que solo crea el SQLite.
