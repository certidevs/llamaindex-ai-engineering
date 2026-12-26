import csv
from llama_index.core import Document
from pathlib import Path

AQUI = Path(__file__).resolve().parent
DATOS = AQUI.parents[1] / "datos"


def cargar_fichas(limite=3):
    with open(DATOS / "productos.csv", encoding="utf-8-sig", newline="") as fichero:
        filas = list(csv.DictReader(fichero))[:limite]
    return [
        Document(
            id_=f"producto-{fila['producto_id']}",
            text=f"{fila['producto']}: {float(fila['precio']):.2f} €".replace(".", ","),
            metadata={"categoria": fila["categoria"]},
        )
        for fila in filas
    ]


if __name__ == "__main__":
    for ficha in cargar_fichas():
        print(ficha.id_, ficha.metadata, ficha.text)
