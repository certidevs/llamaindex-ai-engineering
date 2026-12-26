# Almacenes vectoriales, de documentos y de chat

`almacenes_base.py` monta los tres almacenes; `mostrar_almacenes.py`, `inspeccionar.py` y `guardar.py`
los abren y guardan; `chat.py` guarda una conversación por clave; `crear_qdrant.py` y `qdrant_local.py`
lo hacen con un almacén externo; `preparar_medidas.py` y `medir_medidas.py` cronometran dos índices de
prueba, y `medir_una.py` solo se ejecuta con el número de trozos, porque lo llama el otro.
Ninguno llama a un modelo.
