# Prácticas del módulo 1

| Práctica | Qué se trabaja |
|---|---|
| [`practica_1.py`](practica_1.py) | Cargar documentos, trocearlos y que cada nodo sepa de qué fichero viene |
| [`practica_2.py`](practica_2.py) | Un motor de consulta con un modelo de mentira: respuesta, fuentes y prompt |
| [`practica_3.py`](practica_3.py) | El tamaño del trozo y cuántos fragmentos llegan al prompt |

Ejecuta cada práctica desde la raíz del repositorio:

```bash
uv run python 01-fundamentos/practicas/practica_1.py
```

Cada fichero empieza con el enunciado y termina en `comprobar()`, que falla con un mensaje
mientras queden funciones sin resolver. La solución está en
[`soluciones/`](soluciones/) y, al terminar, imprime `Práctica superada.`.

Ninguna práctica llama a la API: los documentos salen de `datos/` y el modelo de lenguaje es
una clase escrita a mano que responde siempre lo mismo. Las que montan un índice usan
`MockEmbedding`, vectores de prueba deterministas que no descargan nada.
