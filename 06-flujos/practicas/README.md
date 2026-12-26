# Prácticas del módulo 6

| Práctica | Qué se trabaja |
|---|---|
| [`practica_1.py`](practica_1.py) | Un flujo de tres pasos con sus dos ramas, ejecutándolo entero sin modelo |
| [`practica_2.py`](practica_2.py) | El estado compartido, el contador de reintentos y el tope que corta el bucle |
| [`practica_3.py`](practica_3.py) | La huella de cada fichero y las tres decisiones de la tubería de documentos |

Ejecuta cada práctica desde la raíz del repositorio:

```bash
uv run python 06-flujos/practicas/practica_2.py
```

Cada fichero empieza con el enunciado y termina en `comprobar()`, que falla con un mensaje
mientras queden funciones sin resolver. La solución está en
[`soluciones/`](soluciones/) e imprime `Práctica superada.` al acabar.

Las tres trabajan solo con los eventos y el estado del flujo: no construyen índices ni llaman a
ninguna API, así que no gastan saldo y se pueden repetir todas las veces que haga falta.
