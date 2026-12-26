import csv
from collections import Counter
from pathlib import Path

import matplotlib

matplotlib.use("Agg")  # guarda el PNG sin abrir una ventana
import matplotlib.pyplot as plt

AQUI = Path(__file__).resolve().parent
DATOS = AQUI.parents[1] / "datos"

with (DATOS / "pedidos.csv").open(encoding="utf-8", newline="") as f:
    conteo = Counter((p["fecha"][5:7], p["canal"]) for p in csv.DictReader(f))
meses = ["ene", "feb", "mar", "abr", "may", "jun", "jul", "ago", "sep", "oct", "nov", "dic"]
figura, eje = plt.subplots(figsize=(9, 4.5))
base = [0] * 12
for canal in ["Web", "App", "Tienda"]:
    valores = [conteo[f"{m:02d}", canal] for m in range(1, 13)]
    eje.bar(meses, valores, bottom=base, label=canal)
    base = [b + v for b, v in zip(base, valores)]
eje.set_title("Pedidos por mes y canal en 2025")
eje.set_ylim(0, 400)
eje.set_yticks(range(0, 401, 100))
eje.legend(loc="upper left")
figura.savefig(str(AQUI / "pedidos_2025.png"), dpi=150)
print("pedidos_2025.png guardado")
