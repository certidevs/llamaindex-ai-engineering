"""Descarga los datos de Brújula y los deja en la carpeta datos de este repositorio.

Uso, desde la raíz del repositorio:

    uv run python datos/descargar.py

Baja asistente.zip, lo descomprime y copia sus datos junto a este fichero. Si el
zip ya está descargado, no vuelve a bajarlo. Los datos no se suben a Git.
"""

import shutil
import sys
import tempfile
import urllib.request
import zipfile
from pathlib import Path

URL = "https://files.certidevs.com/downloads/1866af1a10f4225e/asistente.zip"
AQUI = Path(__file__).resolve().parent
ZIP = AQUI / "asistente.zip"

# Solo los ficheros que usan los módulos de este repositorio.
REQUERIDOS = [
    "productos.csv",
    "pedidos.csv",
    "lineas_pedido.csv",
    "existencias.csv",
    "mensajes.csv",
    "politicas/calzado.md",
    "politicas/devoluciones.md",
    "politicas/envios.md",
    "politicas/garantia.md",
    "adjuntos/caja-56145.jpg",
    "adjuntos/extracto-56135.pdf",
    "buzon/buzon-1.txt",
    "buzon/buzon-2.txt",
]


def descargar() -> None:
    if ZIP.exists():
        print(f"Ya está descargado: {ZIP.name}")
        return
    print("Descargando asistente.zip...")
    with urllib.request.urlopen(URL, timeout=120) as respuesta, ZIP.open("wb") as destino:
        shutil.copyfileobj(respuesta, destino)


def descomprimir() -> None:
    with tempfile.TemporaryDirectory(prefix="llamaindex-datos-") as temporal:
        temporal = Path(temporal)
        with zipfile.ZipFile(ZIP) as archivo:
            raiz = temporal.resolve()
            for miembro in archivo.infolist():
                ruta = (temporal / miembro.filename).resolve()
                if raiz not in ruta.parents and ruta != raiz:
                    raise ValueError(f"Ruta no válida dentro del ZIP: {miembro.filename}")
            archivo.extractall(temporal)
        origen = temporal / "asistente" / "datos"
        if not origen.is_dir():
            sys.exit("El zip no contiene la carpeta asistente/datos: revisa la descarga.")
        shutil.copytree(origen, AQUI, dirs_exist_ok=True)
        leeme = temporal / "asistente" / "LEEME.txt"
        if leeme.exists():
            shutil.copyfile(leeme, AQUI / "LEEME.txt")


def comprobar() -> None:
    faltan = [nombre for nombre in REQUERIDOS if not (AQUI / nombre).is_file()]
    if faltan:
        sys.exit("Faltan ficheros de datos: " + ", ".join(faltan))
    print(f"Listo: {len(REQUERIDOS)} ficheros comprobados en datos/")


if __name__ == "__main__":
    descargar()
    descomprimir()
    comprobar()