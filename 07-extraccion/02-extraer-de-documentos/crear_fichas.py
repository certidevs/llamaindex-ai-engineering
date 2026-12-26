import csv
from pathlib import Path

AQUI = Path(__file__).resolve().parent
DATOS = AQUI.parents[1] / "datos"

# número: descripción, tallas, peso, garantía, peso real en gramos, meses reales
FICHAS = {
    101: ("Bota de caña alta para senderos con piedra.", "Tallas: de la 36 a la 46.",
          "Peso: 610 g cada bota.", "Garantía: 3 años.", 1220, 36),
    102: ("Bota de cuero para travesías de varios días.", "Tallas: de la 36 a la 46.",
          "Peso del par: 1,4 kg.", "Garantía: 36 meses.", 1400, 36),
    103: ("Zapatilla ligera con suela de montaña.", "Tallas: de la 36 a la 46.",
          "El par pesa 640 g.", "Tres años de garantía.", 640, 36),
    104: ("Zapatilla con membrana impermeable.", "Tallas: de la 36 a la 46.",
          "Peso por zapatilla: 330 g.", "Garantía: 3 años.", 660, 36),
    105: ("Sandalia con puntera para cruzar ríos.", "Tallas: de la 36 a la 46.",
          "Peso: 520 g el par.", "Garantía: 3 años.", 520, 36),
    106: ("Bota forrada para nieve y frío.", "Tallas: de la 36 a la 46.",
          "Pesan 1,9 kg el par.", "Garantía: 3 años.", 1900, 36),
    107: ("Chaqueta cortavientos con capucha.", "Tallas: XS, S, M, L y XL.",
          "Peso en la talla M: 420 g.", "Garantía: 3 años.", 420, 36),
    108: ("Chaqueta de plumón para el invierno.", "De la XS a la XL.",
          "Solo 0,38 kg en la talla M.", "Garantía: 3 años.", 380, 36),
    109: ("Capa intermedia de forro polar.", "Tallas: XS, S, M, L y XL.",
          "Peso: 290 gramos.", "", 290, None),
    113: ("Guantes térmicos para el frío.", "Tallas: XS, S, M, L y XL.",
          "Peso del par: 85 g.", "Garantía: 3 años.", 85, 36),
    114: ("Gorro de punto para el frío.", "Talla única.",
          "", "Garantía: 3 años.", None, 36),
    115: ("Pack de 2 pares de calcetines de lana.", "Tallas: XS, S, M, L y XL.",
          "Cada par pesa 60 g.", "Garantía: 3 años.", 120, 36),
    116: ("Mochila compacta de 20 litros para un día.", "Talla única.",
          "Vacía pesa 540 g.", "Garantía: 3 años.", 540, 36),
    117: ("Mochila de 35 litros para fin de semana.", "Talla única.",
          "Peso: 1,1 kg. Con la funda, que va incluida, 1,2 kg.", "Garantía: 3 años.",
          1200, 36),
    118: ("Mochila de 60 litros para travesías.", "Talla única.",
          "Peso: 2,1 kg.", "Garantía de 2 años.", 2100, 24),
    121: ("Tienda de dos plazas, montaje rápido.", "Talla única.",
          "Peso mínimo 1,8 kg; con funda y piquetas incluidas, 2,2 kg.",
          "Garantía: 3 años.", 2200, 36),
    123: ("Saco de plumón para noches bajo cero.", "Talla única.",
          "Con la bolsa de compresión, 1,15 kg.", "Garantía: 3 años.", 1150, 36),
    124: ("Colchoneta aislante enrollable.", "Talla única.",
          "Peso: 560 g.", "Garantía: 3 años.", 560, 36),
    127: ("Frontal recargable de 300 lúmenes con 3 pilas AAA.", "Talla única.",
          "Con pilas pesa 88 g; sin ellas, 62 g.", "Garantía: 3 años.", 88, 36),
    132: ("Cantimplora de aluminio de un litro.", "Talla única.",
          "Peso en vacío: 0,15 kg.", "", 150, None),
}
TALLAS = {"Tallas: de la 36 a la 46.": " ".join(map(str, range(36, 47))),
          "Tallas: XS, S, M, L y XL.": "XS S M L XL", "De la XS a la XL.": "XS S M L XL",
          "Talla única.": "Única"}

with (DATOS / "productos.csv").open(encoding="utf-8", newline="") as f:
    catalogo = {int(p["producto_id"]): p for p in csv.DictReader(f)}

(AQUI / "fichas").mkdir(exist_ok=True)
reales = []
for numero, (descripcion, tallas, peso, garantia, gramos, meses) in FICHAS.items():
    producto = catalogo[numero]
    lineas = [f"# {producto['producto']}", descripcion, tallas, peso, garantia]
    texto = "\n".join(linea for linea in lineas if linea)
    (AQUI / "fichas" / f"{numero}.md").write_text(texto + "\n", encoding="utf-8")
    reales.append({"fichero": f"{numero}.md", "nombre": producto["producto"],
                   "categoria": producto["categoria"], "tallas": TALLAS[tallas],
                   "peso_g": gramos, "garantia_meses": meses})

with (AQUI / "fichas_reales.csv").open("w", newline="", encoding="utf-8") as f:
    salida = csv.DictWriter(f, fieldnames=list(reales[0]))
    salida.writeheader()
    salida.writerows(reales)
print(f"{len(reales)} fichas en fichas/ y los datos correctos en fichas_reales.csv")
