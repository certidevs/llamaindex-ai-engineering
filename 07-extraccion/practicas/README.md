# Prácticas del módulo 7

| Práctica | Qué se trabaja |
|---|---|
| [`practica_1.py`](practica_1.py) | Una forma de pedido y los avisos que da cuando una fila no la cumple |
| [`practica_2.py`](practica_2.py) | Leer una tabla, pasarla a diccionario y a markdown, y contar lo que falta |
| [`practica_3.py`](practica_3.py) | Montar la base de la tienda y escribir las consultas a mano |

Ejecuta cada práctica desde la raíz del repositorio:

```bash
uv run python 07-extraccion/practicas/practica_3.py
```

Cada fichero empieza con el enunciado y termina en `comprobar()`, que falla con un mensaje mientras
queden funciones sin resolver. La solución está en [`soluciones/`](soluciones/) e imprime
`Práctica superada.` al acabar.

Las tres no llaman a ningún modelo: usan las formas de Pydantic, los CSV del repositorio y un SQLite
que se monta en una carpeta temporal. No gastan saldo.
