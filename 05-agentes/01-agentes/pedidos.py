import csv
from pathlib import Path

AQUI = Path(__file__).resolve().parent
DATOS = AQUI.parents[1] / "datos"


def leer(nombre):
    with (DATOS / nombre).open(encoding="utf-8", newline="") as fichero:
        return list(csv.DictReader(fichero))


def consultar_pedido(pedido_id):
    """Busca un pedido por su número: cliente, estado, fecha de compra,
    total y productos."""
    productos = [
        f"{linea['unidades']} x {linea['producto']}"
        for linea in leer("lineas_pedido.csv")
        if linea["pedido_id"] == str(pedido_id)
    ]
    for pedido in leer("pedidos.csv"):
        if pedido["pedido_id"] == str(pedido_id):
            return (
                f"Pedido {pedido_id} de {pedido['cliente']}: estado {pedido['estado']}, "
                f"comprado el {pedido['fecha'][:10]}, total {pedido['total']} euros, "
                f"productos: {', '.join(productos)}."
            )
    return f"El pedido {pedido_id} no consta."
