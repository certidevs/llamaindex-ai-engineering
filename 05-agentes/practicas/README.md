# Prácticas del módulo 5

| Práctica | Qué se trabaja |
|---|---|
| [`practica_1.py`](practica_1.py) | Montar un juego de herramientas con nombres que no se repitan y descripciones que digan qué hay dentro |
| [`practica_2.py`](practica_2.py) | Una herramienta que cambia datos y pide permiso a una persona antes de escribir |
| [`practica_3.py`](practica_3.py) | Ejecutar un agente con un modelo de mentira y comprobar qué herramientas usa |

Ejecuta cada práctica desde la raíz del repositorio:

```bash
uv run python 05-agentes/practicas/practica_3.py
```

Cada fichero empieza con el enunciado y termina en `comprobar()`, que falla con un mensaje
mientras queden funciones sin resolver. La solución está en
[`soluciones/`](soluciones/) e imprime `Práctica superada.` al acabar.

Las tres usan vectores de prueba y un modelo de mentira escritos en el propio fichero: no llaman a
ninguna API y no gastan saldo, así que se pueden repetir todas las veces que haga falta.
