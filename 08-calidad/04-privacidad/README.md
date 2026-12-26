# Privacidad y seguridad de los datos

El cuaderno `privacidad.ipynb` sigue el recorrido de una consulta, limpia los datos antes de
indexar, pone el filtro en el programa, borra los datos de una persona de cada almacén y vuelve a
comprobar que ya no están.

`sin_conexion.py` es el mismo recorrido con modelos en el equipo, que necesita Ollama instalado y el
grupo `local`; no gasta saldo porque no envía nada. El resto del cuaderno llama a la API y gasta.

El cuaderno se ejecuta desde esta carpeta y lee los datos de `../../datos`; los ficheros que escribe se quedan aquí.
