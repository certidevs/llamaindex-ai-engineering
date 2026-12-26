# Prácticas del módulo 8

| Práctica | Qué se trabaja |
|---|---|
| [`practica_1.py`](practica_1.py) | El `hit_rate`, el `mrr` y la precisión a `k`, calculados a mano sobre lo que trae un recuperador |
| [`practica_2.py`](practica_2.py) | Limpiar un mensaje antes de indexarlo: metadatos personales y datos escritos en el texto |
| [`practica_3.py`](practica_3.py) | La lista de comprobación: duplicados, revisiones sin evidencia y veredicto |

Ejecuta cada práctica desde la raíz del repositorio:

```bash
uv run python 08-calidad/practicas/practica_1.py
```

Cada fichero empieza con el enunciado y termina en `comprobar()`, que falla con un mensaje mientras
queden funciones sin resolver. La solución está en [`soluciones/`](soluciones/) e imprime
`Práctica superada.` al acabar.

Las tres usan los datos de prueba que están escritos en el propio fichero y los números que ya sabes
que tienen que salir: no montan índices ni llaman a ningún modelo, así que no gastan saldo.
