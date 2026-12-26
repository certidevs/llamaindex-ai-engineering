import csv
from docx import Document
from pathlib import Path

AQUI = Path(__file__).resolve().parent
DATOS = AQUI.parents[1] / "datos"

with open(DATOS / "productos.csv", encoding="utf-8-sig", newline="") as fichero:
    producto = next(f for f in csv.DictReader(fichero) if f["producto_id"] == "121")
ficha = Document()
ficha.add_heading(producto["producto"], level=1)
ficha.add_paragraph(f"Categoría: {producto['categoria']}")
ficha.add_paragraph(f"Precio: {float(producto['precio']):.2f} €")
ficha.save("entrada/fichas/tienda-cabrales-2p.docx")
