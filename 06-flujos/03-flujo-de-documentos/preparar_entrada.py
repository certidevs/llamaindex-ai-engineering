import shutil
from pathlib import Path

AQUI = Path(__file__).resolve().parent
DATOS = AQUI.parents[1] / "datos"
ENTRADA = AQUI / "entrada"

shutil.rmtree(ENTRADA, ignore_errors=True)
ENTRADA.mkdir()

buenos = sorted((DATOS / "politicas").glob("*.md")) + [
    DATOS / "productos.csv",
    DATOS / "buzon" / "buzon-1.txt",
    DATOS / "buzon" / "buzon-2.txt",
    DATOS / "adjuntos" / "extracto-56135.pdf",
]
for fichero in buenos:
    shutil.copy(fichero, ENTRADA)

# Dos ficheros con problemas: una foto y un PDF de una descarga cortada
shutil.copy(DATOS / "adjuntos" / "caja-56145.jpg", ENTRADA)
pdf = (DATOS / "adjuntos" / "extracto-56135.pdf").read_bytes()
(ENTRADA / "extracto-cortado.pdf").write_bytes(pdf[:400])

print(len(list(ENTRADA.iterdir())), "ficheros en entrada/")
