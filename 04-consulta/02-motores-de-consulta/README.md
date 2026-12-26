# Motores de consulta y síntesis de la respuesta

`base.py` prepara el índice y `plantillas.py` enseña el prompt que recibe el modelo en cada modo
de síntesis; `plantilla_propia.py` cambia esa plantilla y `comparar_modos.py` compara las
respuestas de los modos; `streaming.py` recibe la respuesta por partes.
Los tres últimos llaman a la API y gastan saldo.
