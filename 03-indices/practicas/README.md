# Prácticas del módulo 3

| Práctica | Qué se trabaja |
|---|---|
| [`practica_1.py`](practica_1.py) | Guardar el índice, recargarlo y comprobar que responde lo mismo |
| [`practica_2.py`](practica_2.py) | Dos índices con nombre propio en el mismo almacén |
| [`practica_3.py`](practica_3.py) | Añadir y quitar documentos sin rehacer el índice |

Ejecuta cada práctica desde la raíz del repositorio:

```bash
uv run python 03-indices/practicas/practica_1.py
```

Cada fichero empieza con el enunciado y termina en `comprobar()`, que falla con un mensaje
mientras queden funciones sin resolver. La solución está en
[`soluciones/`](soluciones/) e imprime `Práctica superada.` al acabar.

Ninguna práctica llama a la API. Los índices usan `MockEmbedding`, vectores de prueba
deterministas que no descargan nada, así que se pueden ejecutar muchas veces seguidas.
