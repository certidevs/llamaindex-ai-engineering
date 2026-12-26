import csv
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import Paragraph, SimpleDocTemplate, Table, TableStyle

AQUI = Path(__file__).resolve().parent
DATOS = AQUI.parents[1] / "datos"

TALLAS = ["XS", "S", "M", "L", "XL"]

stock = {}
with (DATOS / "existencias.csv").open(encoding="utf-8", newline="") as f:
    for r in csv.DictReader(f):
        if r["talla"] in TALLAS:
            stock.setdefault(r["producto"], {})[r["talla"]] = int(r["unidades"])

filas = [["Producto"] + TALLAS]
for producto, por_talla in stock.items():
    filas.append([producto] + [str(por_talla[t] or "") for t in TALLAS])

tabla = Table(filas)
tabla.setStyle(TableStyle([("GRID", (0, 0), (-1, -1), 0.5, colors.grey)]))
estilo = getSampleStyleSheet()
documento = SimpleDocTemplate(str(AQUI / "existencias_ropa.pdf"))
documento.build([Paragraph("Existencias de ropa por talla", estilo["Title"]),
                 Paragraph("Una casilla vacía significa que no quedan unidades.",
                           estilo["Normal"]), tabla])
print("existencias_ropa.pdf:", len(filas) - 1, "productos")
