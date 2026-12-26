# Pruebas del repositorio

Se ejecutan con `uv run pytest -q` desde la raíz y no llaman a ninguna API.

| Fichero | Qué comprueba |
|---|---|
| `test_cliente_robusto.py` | Reintentos, esperas crecientes, errores que no se reintentan y el registro |
| `test_evaluador.py` | Aciertos, motivos del fallo, informes en markdown y en JSON |
| `test_servicio_consultas.py` | Validación de la pregunta, corte por similitud, fuentes y fallo del modelo |
| `test_practicas.py` | Que cada enunciado falla con un mensaje claro y su solución pasa |
| `test_cuadernos.py` | Que el código de las celdas de los cuadernos compila y no llevan salidas |
| `test_repositorio.py` | Que los ficheros compilan, los README enlazan y el `REPO.json` está completo |

Las respuestas y los datos de las pruebas son valores escritos en el propio fichero. Las que
montan un índice usan `MockEmbedding`, vectores de prueba deterministas que no descargan nada.
