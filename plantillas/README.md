# Piezas reutilizables

| Fichero | Uso | Prueba |
|---|---|---|
| [`cliente_robusto.py`](cliente_robusto.py) | Reintentos con espera creciente, registro y preguntas que se descartan sin parar el lote | [`tests/test_cliente_robusto.py`](../tests/test_cliente_robusto.py) |
| [`evaluador.py`](evaluador.py) | Un conjunto de preguntas con lo que debe cumplir cada respuesta y su informe | [`tests/test_evaluador.py`](../tests/test_evaluador.py) |
| [`servicio_consultas.py`](servicio_consultas.py) | El esqueleto de una aplicación: validar, recuperar, cortar por similitud y citar | [`tests/test_servicio_consultas.py`](../tests/test_servicio_consultas.py) |

Las tres piezas reciben sus dependencias por fuera: el modelo, el recuperador y el generador se
pasan al construirlas. Así se pueden probar con piezas de mentira, como hacen las pruebas, y en
un proyecto propio se les pone lo de verdad. No imprimen nada por pantalla: registran.
