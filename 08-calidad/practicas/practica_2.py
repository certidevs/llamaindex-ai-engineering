"""Práctica 2. Limpiar un mensaje antes de guardarlo en el índice.

El índice guarda todo lo que se le da y lo devuelve tal cual a quien pregunte. Lo que hay que
quitar va antes de indexar: los metadatos que identifican a la persona y los datos que aparecen
escritos en el texto. Aquí escribes las tres funciones que lo hacen y las compruebas con un mensaje
de cliente.

Resuélvela y ejecútala desde la raíz del repositorio:

    uv run python 08-calidad/practicas/practica_2.py

Termina en `comprobar()`, que falla mientras quede alguna función sin resolver.
"""

import re

PERSONALES = ("nombre", "correo", "telefono")

MENSAJE = (
    "Pedido: chaqueta impermeable, talla M. Escríbeme a ana.ejemplo@correo.com o al 600123123 "
    "si no llega el viernes."
)

METADATOS = {
    "file_name": "buzon-1.txt",
    "pedido_id": "56128",
    "nombre": "Ana",
    "correo": "ana.ejemplo@correo.com",
    "telefono": "600123123",
}


def limpiar_metadatos(metadata: dict) -> dict:
    # TODO: devuelve una copia de `metadata` sin las claves de PERSONALES, conservando el resto
    # y su orden.
    raise NotImplementedError("Pendiente: quita las claves en limpiar_metadatos()")


def redactar(texto: str) -> str:
    # TODO: sustituye en `texto` las direcciones de correo por "[correo]" y los teléfonos de
    # nueve dígitos por "[telefono]", con re.sub.
    raise NotImplementedError("Pendiente: sustituye los datos en redactar()")


def quedan(texto: str) -> bool:
    # TODO: True si en `texto` queda alguna dirección de correo o algún teléfono de nueve
    # dígitos; False si no.
    raise NotImplementedError("Pendiente: comprueba en quedan()")


def comprobar() -> None:
    metadata = limpiar_metadatos(METADATOS)
    assert not set(metadata) & set(PERSONALES), f"Sobran claves: {sorted(metadata)}"
    assert metadata["file_name"] == "buzon-1.txt" and metadata["pedido_id"] == "56128"
    assert list(metadata) == ["file_name", "pedido_id"], "Se ha cambiado el orden"
    assert "nombre" in METADATOS, "limpiar_metadatos no debería tocar el original"

    limpio = redactar(MENSAJE)
    assert "[correo]" in limpio and "[telefono]" in limpio, limpio
    assert "ana.ejemplo@correo.com" not in limpio and "600123123" not in limpio
    assert "chaqueta impermeable" in limpio, "Se ha borrado lo que sí hace falta"
    assert not quedan(limpio), "Queda algún dato personal en el texto"

    assert quedan(MENSAJE), "El mensaje original debería tener datos"
    assert quedan("Escríbeme a uno@dos.es") and quedan("Llama al 611223344")
    assert not quedan("Escríbeme cuando puedas"), "Un mensaje sin datos no debería saltar"
    assert len(re.findall(r"\[correo\]", redactar("a@b.es c@d.es"))) == 2
    print("El mensaje queda sin datos personales y conserva lo que pregunta.")


if __name__ == "__main__":
    comprobar()
    print("Práctica superada.")
