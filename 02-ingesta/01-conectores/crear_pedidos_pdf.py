import csv
from reportlab.pdfgen import canvas
from pathlib import Path

AQUI = Path(__file__).resolve().parent
DATOS = AQUI.parents[1] / "datos"

with open(DATOS / "pedidos.csv", encoding="utf-8-sig", newline="") as fichero:
    pedidos = list(csv.DictReader(fichero))[:8]
pdf = canvas.Canvas("entrada/pedidos/pedidos.pdf")
for pagina in range(2):
    pdf.drawString(40, 760, "Pedido | Fecha")
    for i, pedido in enumerate(pedidos[pagina * 4 : pagina * 4 + 4]):
        pdf.drawString(40, 720 - i * 24, f"{pedido['pedido_id']} | {pedido['fecha']}")
    pdf.showPage()
pdf.save()
