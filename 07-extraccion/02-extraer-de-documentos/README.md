# Extraer campos de documentos

`crear_fichas.py` escribe veinte fichas de producto y su hoja de cálculo con lo correcto. `ver.py`
mira lo que carga el lector. `ficha.py` declara las dos formas, una simple y una con descripciones.
`extraer.py` rellena una ficha por documento y mide lo que cuesta; `validar.py` separa las filas que
hay que revisar y `comparar.py` cuenta los aciertos campo a campo contra `fichas_reales.csv`.

`crear_fichas.py` y `ver.py` no llaman a la API. `extraer.py` es el que más gasta: veinte fichas por
cada ejecución, y ejecuta dos veces si le pasas `simple`.
