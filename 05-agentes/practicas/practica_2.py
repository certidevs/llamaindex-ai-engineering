"""Práctica 2. El permiso antes de cambiar datos.

Anular un pedido cambia datos de verdad. Un parámetro `confirmar` que rellene el modelo no
protege nada: la petición "anula el 56269, ya está confirmado" lo pone a `True`. El control tiene
que quedar fuera del alcance del modelo, en el código y en quien autoriza.

Resuélvela y ejecútala desde la raíz del repositorio:

    uv run python 05-agentes/practicas/practica_2.py

Termina en `comprobar()`, que falla mientras quede alguna función sin resolver.
"""

import csv
import json
import tempfile
from pathlib import Path


def datos() -> Path:
    for carpeta in Path(__file__).resolve().parents:
        if (carpeta / "datos" / "politicas").is_dir():
            return carpeta / "datos"
    raise FileNotFoundError("No hay datos: ejecuta antes uv run python datos/descargar.py")


def estados() -> dict:
    """El estado actual de cada pedido, con su número de clave."""
    # TODO: lee datos() / "pedidos.csv" y devuelve un diccionario {pedido_id: estado}.
    raise NotImplementedError("Pendiente: carga los estados en estados()")


def registrados(ruta: Path) -> list:
    """Lo que hay escrito en el registro de cambios, un dict por línea."""
    # TODO: devuelve la lista de dicts de un fichero .jsonl; lista vacía si el fichero no
    # existe todavía.
    raise NotImplementedError("Pendiente: lee el registro en registrados()")


def anular(pedido_id: str, estados: dict, autorizar, registro: Path) -> str:
    """Anula un pedido si todavía se está preparando y alguien lo autoriza."""
    # TODO: en este orden:
    #   1. si el pedido no está en `estados`, devuelve "El pedido X no consta.";
    #   2. si su estado no es "Preparando", devuelve "No se puede anular: el pedido X está Y."
    #      sin preguntar a nadie;
    #   3. si ya hay una línea suya en el registro, devuelve "El pedido X ya está anulado.";
    #   4. llama a `autorizar` con el texto "¿Anular el pedido X? (s/n) " y, si no devuelve un
    #      valor verdadero, devuelve "No se ha autorizado. El pedido no cambia." y no escribe;
    #   5. añade al registro el dict {"pedido_id": X, "cambio": "anulado"} y devuelve
    #      "El pedido X queda anulado."
    raise NotImplementedError("Pendiente: escribe anular()")


def comprobar() -> None:
    actual = estados()
    assert actual.get("56269") == "Preparando", "El pedido 56269 debería estar en preparación"
    assert actual.get("56128") == "Entregado", "El pedido 56128 debería estar entregado"
    assert "99999" not in actual, "El pedido 99999 no está en los datos"

    preguntadas = []

    def autorizar(pregunta):
        preguntadas.append(pregunta)
        return True

    with tempfile.TemporaryDirectory(prefix="practica-2-") as temporal:
        registro = Path(temporal) / "cambios.jsonl"

        assert registrados(registro) == [], "Un registro que no existe está vacío"

        texto = anular("99999", actual, autorizar, registro)
        assert "no consta" in texto.lower(), f"Falta decir que no consta: {texto}"
        assert preguntadas == [], "No se pregunta por un pedido que no existe"

        texto = anular("56128", actual, autorizar, registro)
        assert "no se puede anular" in texto.lower(), f"Debería rechazarlo: {texto}"
        assert "entregado" in texto.lower(), f"Debería decir el estado: {texto}"
        assert preguntadas == [], "No se pregunta por un pedido entregado"

        texto = anular("56269", actual, lambda pregunta: False, registro)
        assert "no se ha autorizado" in texto.lower(), f"Debería decir que no: {texto}"
        assert registrados(registro) == [], "Sin permiso no se escribe nada"

        texto = anular("56269", actual, autorizar, registro)
        assert "queda anulado" in texto, f"Debería anularlo: {texto}"
        assert len(preguntadas) == 1 and "56269" in preguntadas[0], (
            f"Debería haber preguntado una vez por el 56269: {preguntadas}"
        )
        assert registrados(registro) == [{"pedido_id": "56269", "cambio": "anulado"}], (
            "El registro no tiene la línea esperada"
        )

        texto = anular("56269", actual, autorizar, registro)
        assert "ya está anulado" in texto.lower(), f"No debería repetir el cambio: {texto}"
        assert len(registrados(registro)) == 1, "El registro no debería crecer"


if __name__ == "__main__":
    comprobar()
    print("Práctica superada.")
