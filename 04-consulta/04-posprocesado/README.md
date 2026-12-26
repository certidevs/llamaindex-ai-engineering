# Filtros, reordenación y encaminamiento

`base.py` prepara el índice, `cortes.py` deja solo los nodos que pasan un umbral, `nota_teide.py`
ordena por otra medida, `reordenar.py` compara los posprocesadores y `encaminar.py` decide con el
modelo a qué departamento manda cada mensaje. Solo `encaminar.py` llama a la API y gasta saldo.
