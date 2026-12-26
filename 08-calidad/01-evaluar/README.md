# Evaluar la recuperación y la respuesta

El cuaderno `evaluar.ipynb` recorre la lección entera: construye el índice, calcula `hit_rate` y
`mrr` a mano, repite la medida con `RetrieverEvaluator`, pide a un juez la fidelidad de diez
respuestas y vuelve a medir cambiando el `top_k`.

`modelos.py` configura el modelo y los embeddings locales. El cuaderno se ejecuta celda a celda: las
celdas de recuperación y las de fidelidad llaman a la API y gastan saldo; la última, al cambiar el
`top_k`, también.

El cuaderno se ejecuta desde esta carpeta y lee los datos de `../../datos`.
