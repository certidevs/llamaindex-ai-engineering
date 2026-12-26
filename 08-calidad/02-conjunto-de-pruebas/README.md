# Construir un conjunto de preguntas de prueba

El cuaderno `conjunto.ipynb` monta el índice con identificadores de nodo estables, anota veinte
casos con sus documentos esperados y la respuesta corta, compara `top_k` de 1 y de 3 para ver qué
casos cambian, y usa el modelo para generar dos preguntas de borrador a partir de una política.

`modelos.py` configura el modelo y los embeddings. Solo la última celda llama al modelo; el resto
recupera nodos y no gasta saldo.

El cuaderno se ejecuta desde esta carpeta y lee los datos de `../../datos`.
