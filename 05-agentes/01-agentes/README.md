# Agentes: herramientas, memoria y estado

`pedidos.py` busca un pedido en dos CSV sin índices y es la primera herramienta; `agente_pedido.py`
y `pasos.py` crean el `FunctionAgent` y muestran sus eventos y sus pasos; `ver_esquema.py` y
`descripcion.py` enseñan el esquema que lee el modelo y cómo el nombre y la documentación deciden la
llamada; `memoria.py` mantiene la conversación entre preguntas; `base.py` prepara el índice de las
normas y `comparar_llamadas.py` cuenta las llamadas del motor de consulta y del agente. Los seis
ficheros que se ejecutan llaman a la API y gastan saldo; `pedidos.py` y `base.py` solo preparan los
datos y el índice.
