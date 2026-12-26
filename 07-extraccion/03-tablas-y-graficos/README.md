# Tablas, gráficos y documentos complejos

`crear_pdf.py` escribe la tabla de existencias en un PDF. `leer_texto.py` lo lee como texto corrido y
pregunta por una casilla; `tabla.py` saca las filas con `pdfplumber` y las convierte en CSV y en
markdown; `nodos.py` compara los dos analizadores sobre ese markdown. `grafico.ipynb` dibuja el
gráfico de pedidos de 2025 y `leer_grafico.py` lo envía como imagen para que el modelo lo lea. La
lección dibuja en el cuaderno; `dibujar_grafico.py` es esa misma celda en un script, sin ventana.

Solo llaman a la API `leer_texto.py` y `leer_grafico.py`. El resto prepara documentos y no gasta.
