import csv
from llama_index.core import Document

with open("entrada/catalogo/productos.csv", encoding="utf-8-sig", newline="") as fichero:
    filas = list(csv.DictReader(fichero))
productos = [Document(text=f"{f['producto']}: {f['precio']} €",
    metadata={"producto_id": f["producto_id"], "categoria": f["categoria"]})
    for f in filas]
print("Filas convertidas:", len(productos))
for producto in productos[:4]:
    print(producto.metadata["producto_id"], producto.text)
