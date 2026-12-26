import csv
from collections import Counter
from pathlib import Path

AQUI = Path(__file__).resolve().parent

CAMPOS = ["nombre", "categoria", "tallas", "peso_g", "garantia_meses"]


def igual(obtenido, real):
    try:
        return float(obtenido) == float(real)
    except ValueError:
        return obtenido == real


with (AQUI / "fichas_reales.csv").open(encoding="utf-8", newline="") as f:
    reales = {r["fichero"]: r for r in csv.DictReader(f)}

for tabla in ["tabla_simple.csv", "tabla.csv"]:
    aciertos, fallos = Counter(), []
    with (AQUI / tabla).open(encoding="utf-8", newline="") as f:
        for fila in csv.DictReader(f):
            real = reales[fila["fichero"]]
            for campo in CAMPOS:
                bien = igual(fila[campo], real[campo])
                aciertos[campo] += bien
                if not bien:
                    fallos.append(f"{fila['fichero']} {campo}: "
                                  f"{fila[campo]} en vez de {real[campo]}")
    print(tabla, "sobre", len(reales))
    for campo in CAMPOS:
        print(f"  {campo:16}{aciertos[campo]:>3}")
    if tabla == "tabla.csv":
        print("\n".join(fallos) or "Sin fallos")
