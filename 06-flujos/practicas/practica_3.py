"""Práctica 3. No indexar dos veces lo que ya está.

Un flujo que procesa una carpeta entera se ejecuta muchas veces sobre los mismos ficheros. Sin
una huella de cada fichero se reindexa todo en cada pasada y el índice se llena de copias. Aquí
escribes las tres decisiones que evitan eso y las compruebas con ficheros de verdad.

Resuélvela y ejecútala desde la raíz del repositorio:

    uv run python 06-flujos/practicas/practica_3.py

Termina en `comprobar()`, que falla mientras quede alguna función sin resolver.
"""

import hashlib
import tempfile
from pathlib import Path

EXTENSIONES = {".md", ".txt", ".csv", ".pdf"}


def huella(ruta: Path) -> str:
    # TODO: devuelve el sha256 de los bytes del fichero, en hexadecimal.
    raise NotImplementedError("Pendiente: calcula la huella en huella()")


def se_puede_leer(ruta: Path) -> bool:
    # TODO: True si la extensión del fichero está en EXTENSIONES.
    raise NotImplementedError("Pendiente: mira la extensión en se_puede_leer()")


def decidir(guardada: str | None, actual: str, ruta: Path) -> str:
    """Devuelve `revisión`, `ya estaba` o `añadido` para un fichero.

    `guardada` es la huella que quedó del fichero en el índice, o None si no está.
    """
    # TODO: si la extensión no está en EXTENSIONES, "revisión"; si hay ficha guardada con la
    # misma huella que el fichero de ahora, "ya estaba"; si no, "añadido".
    raise NotImplementedError("Pendiente: decide en decidir()")


def comprobar() -> None:
    with tempfile.TemporaryDirectory(prefix="practica-3-") as carpeta:
        base = Path(carpeta)
        primero = base / "normas.md"
        primero.write_text("norma uno", encoding="utf-8")
        copia = base / "copia.md"
        copia.write_text("norma uno", encoding="utf-8")
        otro = base / "extracto.pdf"
        otro.write_bytes(b"%PDF-1.4")
        foto = base / "caja.jpg"
        foto.write_bytes(b"\xff\xd8")

        assert huella(primero) == hashlib.sha256(b"norma uno").hexdigest()
        assert huella(primero) == huella(copia), "Dos ficheros iguales deberían dar la misma"
        assert huella(primero) != huella(otro), "Ficheros distintos no deberían coincidir"
        assert len(huella(primero)) == 64, "La huella debería tener 64 caracteres"

        assert se_puede_leer(primero) and se_puede_leer(otro)
        assert not se_puede_leer(foto), "Una foto no se puede leer como documento"

        assert decidir(None, huella(primero), primero) == "añadido"
        assert decidir(huella(primero), huella(copia), copia) == "ya estaba"
        assert decidir(huella(primero), huella(otro), otro) == "añadido"
        assert decidir(huella(foto), huella(foto), foto) == "revisión"
        assert decidir("otra", huella(copia), copia) == "añadido"
        print("Cada fichero recibe su estado.")


if __name__ == "__main__":
    comprobar()
    print("Práctica superada.")
