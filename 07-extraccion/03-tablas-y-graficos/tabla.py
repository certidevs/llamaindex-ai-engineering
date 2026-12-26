import csv
from pathlib import Path

import pdfplumber

AQUI = Path(__file__).resolve().parent

with pdfplumber.open(str(AQUI / "existencias_ropa.pdf")) as pdf:
    filas = pdf.pages[0].extract_table()
print(filas[3])

cabecera, *datos = [[celda or "0" for celda in fila] for fila in filas]
with (AQUI / "existencias_ropa.csv").open("w", newline="", encoding="utf-8") as f:
    csv.writer(f).writerows([cabecera] + datos)

lineas = ["| " + " | ".join(cabecera) + " |", "|" + " --- |" * len(cabecera)]
lineas += ["| " + " | ".join(fila) + " |" for fila in datos]
texto = ("## Existencias de ropa\n\n" + "\n".join(lineas)
         + "\n\n## Reposición\n\nLas tallas agotadas se piden el lunes.\n")
(AQUI / "existencias.md").write_text(texto, encoding="utf-8")

tabla = {f[0]: dict(zip(cabecera[1:], map(int, f[1:]))) for f in datos}
print("Forro polar Gredos en M:", tabla["Forro polar Gredos"]["M"])
print("Tallas agotadas:", sum(n == 0 for tallas in tabla.values() for n in tallas.values()))
print("Más unidades:", max(tabla, key=lambda p: sum(tabla[p].values())))
