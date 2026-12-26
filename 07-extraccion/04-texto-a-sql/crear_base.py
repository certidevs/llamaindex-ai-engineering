import csv
import sqlite3
from pathlib import Path

AQUI = Path(__file__).resolve().parent
DATOS = AQUI.parents[1] / "datos"

COLUMNAS = {
    "pedidos": ("pedido_id INTEGER PRIMARY KEY, cliente TEXT, ciudad TEXT, fecha TEXT, "
                "canal TEXT, estado TEXT, total REAL"),
    "lineas_pedido": ("pedido_id INTEGER, producto TEXT, unidades INTEGER, precio REAL, "
                      "descuento REAL"),
}

(AQUI / "brujula.db").unlink(missing_ok=True)
with sqlite3.connect(str(AQUI / "brujula.db")) as base:
    for nombre, columnas in COLUMNAS.items():
        base.execute(f"CREATE TABLE {nombre} ({columnas})")
        with (DATOS / f"{nombre}.csv").open(encoding="utf-8", newline="") as f:
            filas = [tuple(r.values()) for r in csv.DictReader(f)]
        huecos = ",".join("?" * len(filas[0]))
        base.executemany(f"INSERT INTO {nombre} VALUES ({huecos})", filas)
    base.execute("""CREATE TABLE ventas AS
        SELECT p.*, l.producto, l.unidades, l.precio, l.descuento
        FROM pedidos p JOIN lineas_pedido l ON l.pedido_id = p.pedido_id""")
    for tabla in ["pedidos", "ventas"]:
        print(tabla, base.execute(f"SELECT COUNT(*) FROM {tabla}").fetchone()[0], "filas")
