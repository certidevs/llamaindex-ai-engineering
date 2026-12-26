# Prácticas del módulo 2

| Práctica | Qué se trabaja |
|---|---|
| [`practica_1.py`](practica_1.py) | Convertir cada fila del catálogo en un documento con sus metadatos |
| [`practica_2.py`](practica_2.py) | Trocear con solape y comprobar que el solape existe de verdad |
| [`practica_3.py`](practica_3.py) | Una tubería de ingesta que no repite trabajo en la segunda pasada |

Ejecuta cada práctica desde la raíz del repositorio:

```bash
uv run python 02-ingesta/practicas/practica_2.py
```

Cada fichero empieza con el enunciado y termina en `comprobar()`, que falla con un mensaje
mientras queden funciones sin resolver. La solución está en
[`soluciones/`](soluciones/) e imprime `Práctica superada.` al acabar.

Aquí no se llama a ningún modelo: se trabaja con los documentos, los metadatos y la tubería.
