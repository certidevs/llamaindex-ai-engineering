"""Configuración común de las pruebas. Ninguna prueba llama a una API ni descarga nada."""

import importlib.util
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
PLANTILLAS = RAIZ / "plantillas"
MODULOS = sorted(RAIZ.glob("[0-9][0-9]-*"))


def cargar(ruta):
    """Importa un fichero del repositorio con un nombre propio.

    Hay ficheros que se llaman igual en carpetas distintas, así que la carpeta del fichero va
    primero en el camino de Python y sus vecinos se vuelven a importar desde ella.
    """
    ruta = Path(ruta)
    for vecino in ruta.parent.glob("*.py"):
        sys.modules.pop(vecino.stem, None)
    if str(ruta.parent) in sys.path:
        sys.path.remove(str(ruta.parent))
    sys.path.insert(0, str(ruta.parent))
    nombre = "_".join(ruta.relative_to(RAIZ).with_suffix("").parts)
    especificacion = importlib.util.spec_from_file_location(nombre, ruta)
    modulo = importlib.util.module_from_spec(especificacion)
    # Hay que registrarlo antes de ejecutarlo: los dataclasses con anotaciones aplazadas
    # buscan su propio módulo en sys.modules.
    sys.modules[nombre] = modulo
    especificacion.loader.exec_module(modulo)
    return modulo


def ruta_plantilla(nombre):
    """Devuelve la módulo de `plantillas/` con ese nombre."""
    return cargar(PLANTILLAS / f"{nombre}.py")