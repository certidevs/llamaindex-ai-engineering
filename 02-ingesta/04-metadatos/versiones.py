import shutil
from pathlib import Path

from llama_index.core import SimpleDirectoryReader

AQUI = Path(__file__).resolve().parent
DATOS = AQUI.parents[1] / "datos"


def metadatos(ruta):
    return {
        "file_name": Path(ruta).name,
        "categoria": Path(ruta).parent.name,
    }


def metadatos_version(ruta):
    nombre = Path(ruta).stem
    archivada = nombre.startswith("archivada-")
    tipo = nombre.removeprefix("archivada-").removesuffix("-2025")
    datos = metadatos(ruta)
    datos.update(
        {
            "tipo": tipo,
            "fecha_vigencia": "2025" if archivada else "2026",
            "vigente": "no" if archivada else "sí",
        }
    )
    return datos


def cargar_documentos():
    origen = Path(DATOS / "politicas/devoluciones.md")
    archivo = Path("versiones/politicas/archivada-devoluciones-2025.md")
    if not archivo.exists():
        archivo.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(origen, archivo)

    actuales = SimpleDirectoryReader(
        DATOS / "politicas",
        recursive=True,
        file_metadata=metadatos_version,
        filename_as_id=True,
    ).load_data()
    historicas = SimpleDirectoryReader(
        str(archivo.parent),
        recursive=True,
        file_metadata=metadatos_version,
        filename_as_id=True,
    ).load_data()
    return actuales + historicas
