# Recuperadores y modos de recuperación

`base.py` construye el índice con sus metadatos; `recuperar.py`, `cuantos.py` y `filtrar.py`
prueban la búsqueda vectorial, cuántos fragmentos traen y los filtros de metadato; `fusionar.py`
combina la búsqueda vectorial con `BM25Retriever`; `aciertos.py` cuenta los aciertos con las
preguntas de `preguntas.txt`. Ninguno llama a un modelo.
