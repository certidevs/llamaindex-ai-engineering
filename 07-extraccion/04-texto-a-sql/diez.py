import csv
from collections import Counter
from pathlib import Path

from ayuda import motor

AQUI = Path(__file__).resolve().parent
DATOS = AQUI.parents[1] / "datos"

with (DATOS / "pedidos.csv").open(encoding="utf-8", newline="") as f:
    pedidos = list(csv.DictReader(f))
with (DATOS / "lineas_pedido.csv").open(encoding="utf-8", newline="") as f:
    lineas = list(csv.DictReader(f))
diciembre = [p for p in pedidos if p["fecha"].startswith("2025-12")]
unidades = Counter()
for linea in lineas:
    unidades[linea["producto"]] += int(linea["unidades"])

PREGUNTAS = [
    ("¿Cuántos pedidos hubo en diciembre de 2025?", len(diciembre)),
    ("¿Cuántos pedidos están en estado Preparando?",
     sum(p["estado"] == "Preparando" for p in pedidos)),
    ("¿Cuánto suman todos los pedidos de diciembre de 2025?",
     sum(float(p["total"]) for p in diciembre)),
    ("¿Cuántos pedidos se hicieron el 30 de diciembre de 2025?",
     sum(p["fecha"].startswith("2025-12-30") for p in pedidos)),
    ("¿Cuántos pedidos del canal Web se han devuelto?",
     sum(p["canal"] == "Web" and p["estado"] == "Devuelto" for p in pedidos)),
    ("¿Cuántas unidades de Calcetines Siete Picos hay en los pedidos?",
     unidades["Calcetines Siete Picos"]),
    ("¿Cuántos clientes distintos han hecho pedidos?",
     len({p["cliente"] for p in pedidos})),
    ("¿Qué producto tiene más unidades en los pedidos?", unidades.most_common(1)[0][0]),
    ("¿Cuál es el importe medio de un pedido?",
     sum(float(p["total"]) for p in pedidos) / len(pedidos)),
    ("¿Cuántos pedidos incluyen Botas Aneto?",
     len({x["pedido_id"] for x in lineas if x["producto"] == "Botas Aneto"})),
]


def correcto(filas, esperado):
    if not filas or len(filas) != 1:
        return False
    valor = filas[0][0]
    if isinstance(esperado, str):
        return str(valor) == esperado
    return valor is not None and abs(float(valor) - esperado) < 0.01


for con_ayuda in (False, True):
    sql = motor(con_ayuda)
    aciertos = 0
    print("Con descripción y ejemplos" if con_ayuda else "Solo el esquema")
    for numero, (pregunta, esperado) in enumerate(PREGUNTAS, 1):
        respuesta = sql.query(pregunta)
        filas = respuesta.metadata.get("result")
        if correcto(filas, esperado):
            aciertos += 1
        else:
            obtenido = filas[0][0] if filas else respuesta.response
            print(f"  {numero}. {pregunta}")
            print(f"     sale {obtenido!s:.20}, es {esperado!s:.20}")
    print(f"  {aciertos} de {len(PREGUNTAS)}")
