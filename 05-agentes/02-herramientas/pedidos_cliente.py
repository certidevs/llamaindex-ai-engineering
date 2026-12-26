import csv
from difflib import get_close_matches
from pathlib import Path

AQUI = Path(__file__).resolve().parent
DATOS = AQUI.parents[1] / "datos"


def pedidos_de_cliente(nombre):
    """Busca los pedidos de un cliente por su nombre exacto."""
    with (DATOS / "pedidos.csv").open(encoding="utf-8", newline="") as fichero:
        pedidos = list(csv.DictReader(fichero))
    encontrados = [p for p in pedidos if p["cliente"] == nombre]
    if not encontrados:
        nombres = sorted({p["cliente"] for p in pedidos})
        parecidos = get_close_matches(nombre, nombres, n=3)
        raise ValueError(
            f'No consta ningún cliente llamado "{nombre}". '
            f"Nombres parecidos en los datos: {parecidos}."
        )
    return f"{len(encontrados)} pedidos. Los tres últimos: " + "; ".join(
        f"{p['pedido_id']} del {p['fecha'][:10]}, {p['estado']}, {p['total']} euros"
        for p in encontrados[-3:]
    )
