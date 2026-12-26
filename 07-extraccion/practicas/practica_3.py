"""Práctica 3. Consultar la base de la tienda sin gastar saldo.

La mitad barata de preguntar en lenguaje natural es tener la base bien montada y saber escribirla a
mano. Aquí creas el SQLite con los pedidos unidos a sus líneas y escribes tres consultas que
después comparas con lo mismo calculado desde los CSV, para ver si la consulta es la que supposed.

Resuélvela y ejecútala desde la raíz del repositorio:

    uv run python 07-extraccion/practicas/practica_3.py

Termina en `comprobar()`, que falla mientras quede alguna función sin resolver.
"""

import csv
import sqlite3
import tempfile
from collections import Counter
from pathlib import Path


def ruta_datos() -> Path:
    """La carpeta datos del repositorio; avisa si todavía no se ha descargado."""
    for carpeta in Path(__file__).resolve().parents:
        if (carpeta / "datos" / "pedidos.csv").is_file():
            return carpeta / "datos"
    raise FileNotFoundError("No hay datos: ejecuta antes uv run python datos/descargar.py")


def leer(nombre: str) -> list[dict]:
    with (ruta_datos() / nombre).open(encoding="utf-8", newline="") as fichero:
        return list(csv.DictReader(fichero))


def crear(carpeta: Path) -> None:
    """Crea `carpeta/tienda.db` con la tabla `ventas`: pedidos unidos a sus líneas.

    Una fila por producto de un pedido, con las columnas del pedido y las de la línea.
    """
    # TODO: crea la base en carpeta/"tienda.db" con dos tablas, `pedidos` y `lineas_pedido`, y
    # una tercera `ventas` que una las dos por pedido_id. Borra antes la base si ya existe.
    raise NotImplementedError("Pendiente: monta la base en crear()")


def contar_por_estado(base: sqlite3.Connection, estado: str) -> int:
    # TODO: cuántos pedidos distintos hay en ese estado. Un pedido ocupa varias filas en
    # `ventas`, así que cuenta identificadores distintos.
    raise NotImplementedError("Pendiente: cuenta en contar_por_estado()")


def importe_por_canal(base: sqlite3.Connection) -> dict[str, float]:
    # TODO: suma del importe de cada pedido distinto, agrupado por su canal.
    raise NotImplementedError("Pendiente: suma en importe_por_canal()")


def producto_con_mas_unidades(base: sqlite3.Connection) -> str:
    # TODO: el producto con más unidades vendidas en total.
    raise NotImplementedError("Pendiente: busca en producto_con_mas_unidades()")


def comprobar() -> None:
    pedidos, lineas = leer("pedidos.csv"), leer("lineas_pedido.csv")
    with tempfile.TemporaryDirectory(prefix="practica-3-") as carpeta:
        destino = Path(carpeta)
        crear(destino)
        base = sqlite3.connect(destino / "tienda.db")
        filas = base.execute("SELECT COUNT(*) FROM ventas").fetchone()[0]
        assert filas == len(lineas), f"ventas tiene {filas} filas, se esperan {len(lineas)}"

        for estado in ("Preparando", "Entregado", "Cancelado"):
            esperado = sum(p["estado"] == estado for p in pedidos)
            obtenido = contar_por_estado(base, estado)
            assert obtenido == esperado, f"{estado}: sale {obtenido}, son {esperado}"

        esperados = {}
        for pedido in pedidos:
            esperados[pedido["canal"]] = (
                esperados.get(pedido["canal"], 0.0) + float(pedido["total"])
            )
        obtenidos = importe_por_canal(base)
        assert set(obtenidos) == set(esperados), f"Canales: {set(obtenidos)}"
        for canal, importe in esperados.items():
            assert abs(obtenidos[canal] - importe) < 0.01, f"{canal}: {obtenidos[canal]}"

        unidades = Counter()
        for linea in lineas:
            unidades[linea["producto"]] += int(linea["unidades"])
        esperado = unidades.most_common(1)[0][0]
        obtenido = producto_con_mas_unidades(base)
        assert obtenido == esperado, f"sale {obtenido}, es {esperado}"
        base.close()
        print("Las tres consultas coinciden con lo que dicen los CSV.")


if __name__ == "__main__":
    comprobar()
    print("Práctica superada.")
