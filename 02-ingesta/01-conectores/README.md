# Conectores de datos y lectores

`preparar_fuentes.py` monta la carpeta `entrada/` con copias de los datos; `crear_ficha.py` y
`crear_pedidos_pdf.py` fabrican un `.docx` y unos PDF a partir del CSV; el resto lee con
`SimpleDirectoryReader`, con los lectores de archivo y con una fila convertida en documento.
Ninguno llama a un modelo, así que se pueden ejecutar todos.
