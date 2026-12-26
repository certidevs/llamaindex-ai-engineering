# Trazas e instrumentación

El cuaderno `observabilidad.ipynb` mira los objetos del índice, registra las operaciones con Phoenix,
mide veinte preguntas con su duración, lee una traza y añade un paso propio.

Necesita el servidor de trazas levantado aparte y escuchando en `http://127.0.0.1:6060`; las
bibliotecas que lo envían ya están en el proyecto. Todas las celdas que consultan el asistente
llaman a la API y gastan saldo.

El cuaderno se ejecuta desde esta carpeta y lee los datos de `../../datos`.
