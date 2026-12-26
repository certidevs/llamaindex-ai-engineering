import asyncio
import csv
from pathlib import Path

from flujo_documentos import FlujoDocumentos, abrir_indice

AQUI = Path(__file__).resolve().parent


async def principal():
    indice = abrir_indice()
    resultados = await FlujoDocumentos(indice, timeout=120).run(carpeta=str(AQUI / "entrada"))
    for r in resultados:
        print(f"{r.estado:9} {r.nombre:22} {r.detalle}")
    revisar = [(r.nombre, r.detalle) for r in resultados if r.estado == "revisión"]
    with (AQUI / "revision.csv").open("w", encoding="utf-8", newline="") as fichero:
        csv.writer(fichero).writerows([("fichero", "motivo"), *revisar])
        print(f"Documentos en el índice: {len(indice.ref_doc_info)}")


if __name__ == "__main__":
    asyncio.run(principal())
