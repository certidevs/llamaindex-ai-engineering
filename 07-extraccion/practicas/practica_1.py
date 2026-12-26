"""Práctica 1. Una forma de pedido y los avisos que da cuando falta algo.

La forma que viaja con la petición comprueba el tipo, no el negocio. Aquí declaras la forma de un
pedido, la usas para validar filas que llegan de la tienda y escribes los avisos de un error de
validación, que vienen largos y hay que reducirlos a una línea por campo.

Resuélvela y ejecútala desde la raíz del repositorio:

    uv run python 07-extraccion/practicas/practica_1.py

Termina en `comprobar()`, que falla mientras quede alguna función sin resolver.
"""

from typing import Literal

from pydantic import BaseModel, Field, ValidationError

CANAL = Literal["Web", "App", "Tienda"]
ESTADOS = ("Preparando", "En camino", "Entregado", "Devuelto", "Cancelado")


class Pedido(BaseModel):
    """Un pedido tal como lo espera el almacén."""

    pedido_id: int = Field(gt=0, description="Número de pedido")
    total: float = Field(gt=0, description="Importe del pedido en euros")
    canal: CANAL
    estado: str = Field(description="Uno de " + ", ".join(ESTADOS))


def validar(filas: list[dict]) -> list[Pedido]:
    # TODO: convierte cada fila de `filas` en un Pedido y devuelve la lista de los que se
    # puedan validar. Si alguna fila no se puede, que salte el error: esta función no se
    # come los fallos.
    raise NotImplementedError("Pendiente: valida las filas en validar()")


def motivos(error: ValidationError) -> list[str]:
    # TODO: devuelve una línea por campo con problema, con el nombre del campo y su mensaje,
    # separados por " dos puntos y un espacio", en el orden en que vienen.
    raise NotImplementedError("Pendiente: reduce el error en motivos()")


def comprobar() -> None:
    buenas = [
        {"pedido_id": 56128, "total": 197.1, "canal": "Tienda", "estado": "Entregado"},
        {"pedido_id": 56130, "total": 42.5, "canal": "Web", "estado": "Preparando"},
    ]
    assert len(validar(buenas)) == 2, "Las dos filas buenas deberían validarse"
    pedido = validar(buenas[:1])[0]
    assert pedido.pedido_id == 56128 and pedido.canal == "Tienda"

    mala = {"pedido_id": 0, "total": -1.0, "canal": "Correo", "estado": "Preparando"}
    try:
        validar([mala])
    except ValidationError as error:
        lineas = motivos(error)
    else:
        raise AssertionError("Una fila con el importe en negativo debería saltar un error")
    assert lineas, "Un error debería dar al menos un aviso"
    assert all(": " in linea for linea in lineas), f"Aviso sin campo: {lineas}"
    campos = {linea.split(":")[0] for linea in lineas}
    assert campos == {"pedido_id", "total", "canal"}, f"Campos que no esperaba: {campos}"

    texto = {"pedido_id": "cincuenta y ocho", "total": 10.0, "canal": "App",
             "estado": "Preparando"}
    try:
        validar([texto])
    except ValidationError as error:
        lineas = motivos(error)
        assert len(lineas) == 1 and lineas[0].startswith("pedido_id"), lineas
    else:
        raise AssertionError("Un número escrito con letras debería saltar un error")

    assert "canal" in Pedido.model_fields, "La forma debería declarar el canal"
    assert "Uno de" in Pedido.model_fields["estado"].description
    print("Cada fila mala dice su campo y su motivo.")


if __name__ == "__main__":
    comprobar()
    print("Práctica superada.")
