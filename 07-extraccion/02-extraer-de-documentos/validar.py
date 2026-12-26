import csv
import sys
from collections import Counter
from pathlib import Path

from ficha import CATEGORIAS

AQUI = Path(__file__).resolve().parent


def problemas(fila):
    avisos = []
    if fila["categoria"] not in CATEGORIAS:
        avisos.append("categoría desconocida")
    if not fila["peso_g"]:
        avisos.append("sin peso")
    elif float(fila["peso_g"]) <= 0:
        avisos.append("peso no positivo")
    if not fila["garantia_meses"]:
        avisos.append("sin garantía")
    elif int(fila["garantia_meses"]) < 36:
        avisos.append("garantía menor que la de la tienda")
    return avisos


tabla = sys.argv[1] if len(sys.argv) > 1 else "tabla.csv"
revision, motivos = [], Counter()
with (AQUI / tabla).open(encoding="utf-8", newline="") as f:
    for fila in csv.DictReader(f):
        avisos = problemas(fila)
        if avisos:
            motivos.update(avisos)
            texto = (AQUI / "fichas" / fila["fichero"]).read_text(encoding="utf-8")
            revision.append({"fichero": fila["fichero"], "problema": "; ".join(avisos),
                             "trozo": " | ".join(texto.split("\n")[2:]).strip(" |")})

with (AQUI / "revision.csv").open("w", newline="", encoding="utf-8") as f:
    salida = csv.DictWriter(f, fieldnames=["fichero", "problema", "trozo"])
    salida.writeheader()
    salida.writerows(revision)

print(f"{tabla}: {len(revision)} fichas a revisión")
print(dict(motivos))
for r in revision[:4]:
    print(f"{r['fichero']} {r['problema']}\n  {r['trozo']}")
