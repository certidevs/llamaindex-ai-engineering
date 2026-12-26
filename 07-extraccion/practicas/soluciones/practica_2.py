"""Práctica 2 (resuelta). Una tabla leída, contada y escrita en markdown.

Una tabla de existencias llega como filas sueltas y hace falta tres cosas: un diccionario por
producto y talla para poder preguntar, un markdown con la misma información para que el modelo la
lea entera, y el número de casillas agotadas para avisar del reposición. Escribe las tres.

Resuélvela y ejecútala desde la raíz del repositorio:

    uv run python 07-extraccion/practicas/practica_2.py

Termina en `comprobar()`, que falla mientras quede alguna función sin resolver.
"""

import csv
from pathlib import Path

TALLAS = ["XS", "S", "M", "L", "XL"]


def ruta_datos() -> Path:
    """La carpeta datos del repositorio; avisa si todavía no se ha descargado."""
    for carpeta in Path(__file__).resolve().parents:
        if (carpeta / "datos" / "existencias.csv").is_file():
            return carpeta / "datos"
    raise FileNotFoundError("No hay datos: ejecuta antes uv run python datos/descargar.py")


def leer() -> list[dict]:
    """Las filas de datos()/existencias.csv, como diccionarios."""
    with (ruta_datos() / "existencias.csv").open(encoding="utf-8", newline="") as fichero:
        return list(csv.DictReader(fichero))


def por_producto(filas) -> dict[str, dict[str, int]]:
    """{producto: {talla: unidades}}, solo con las tallas de TALLAS."""
    tabla: dict[str, dict[str, int]] = {}
    for fila in filas:
        if fila["talla"] in TALLAS:
            tabla.setdefault(fila["producto"], {})[fila["talla"]] = int(fila["unidades"])
    return tabla


def a_markdown(tabla) -> str:
    """La tabla en markdown: cabecera, línea separadora y una fila por producto."""
    lineas = ["| Producto | " + " | ".join(TALLAS) + " |", "|" + " --- |" * (len(TALLAS) + 1)]
    lineas += [
        "| " + producto + " | "
        + " | ".join(str(tallas.get(talla, 0)) for talla in TALLAS) + " |"
        for producto, tallas in tabla.items()
    ]
    return "\n".join(lineas) + "\n"


def agotadas(tabla) -> int:
    """Cuántas casillas de la tabla están a cero."""
    return sum(n == 0 for tallas in tabla.values() for n in tallas.values())


def comprobar() -> None:
    filas = leer()
    assert filas, "No se ha leído ninguna fila"
    assert {"producto", "talla", "unidades"} <= set(filas[0]), set(filas[0])

    tabla = por_producto(filas)
    assert tabla, "por_producto no ha devuelto ningún producto"
    for producto, tallas in tabla.items():
        assert set(tallas) <= set(TALLAS), f"{producto} trae tallas de fuera: {set(tallas)}"
        assert all(isinstance(n, int) for n in tallas.values()), "Las unidades son texto"

    lineas = a_markdown(tabla).strip().split("\n")
    assert lineas[0].startswith("| Producto |"), lineas[0]
    assert set(lineas[1].replace("|", "").strip()) <= {"-", " "}, lineas[1]
    assert len(lineas) == len(tabla) + 2, f"{len(lineas)} líneas para {len(tabla)} productos"
    assert all(linea.startswith("| ") and linea.endswith(" |") for linea in lineas[2:])

    esperadas = sum(n == 0 for tallas in tabla.values() for n in tallas.values())
    assert esperadas > 0, "En la tabla deberían quedar tallas agotadas"
    assert agotadas(tabla) == esperadas, f"agotadas ha dado {agotadas(tabla)}, son {esperadas}"
    print(f"{len(tabla)} productos y {esperadas} casillas agotadas.")


if __name__ == "__main__":
    comprobar()
    print("Práctica superada.")
