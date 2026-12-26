# Prácticas del módulo 4

| Práctica | Qué se trabaja |
|---|---|
| [`practica_1.py`](practica_1.py) | Filtrar la búsqueda por metadato y no traer nodos de más |
| [`practica_2.py`](practica_2.py) | El prompt que recibe el modelo y cómo cambiarlo con una plantilla |
| [`practica_3.py`](practica_3.py) | Comprobar que una cita se sostiene y cortar por similitud |

Ejecuta cada práctica desde la raíz del repositorio:

```bash
uv run python 04-consulta/practicas/practica_3.py
```

Cada fichero empieza con el enunciado y termina en `comprobar()`, que falla con un mensaje
mientras queden funciones sin resolver. La solución está en
[`soluciones/`](soluciones/) e imprime `Práctica superada.` al acabar.

Las tres usan un modelo de mentira escrito en el propio fichero: la respuesta ya está escrita
y no se gasta saldo. Así se puede repetir la práctica todas las veces que haga falta.
