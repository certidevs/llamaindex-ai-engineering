"""Práctica 1. Un flujo de tres pasos que se ejecuta entero sin modelo.

Un flujo se puede recorrer completo con un paso que no llama a ningún modelo: es la forma más
rápida de comprobar que las conexiones están bien antes de meter un modelo en medio. Aquí
escribes los dos primeros pasos de un aviso de tienda y lo ejecutas de principio a fin.

Resuélvela y ejecútala desde la raíz del repositorio:

    uv run python 06-flujos/practicas/practica_1.py

Termina en `comprobar()`, que falla mientras quede algún paso sin resolver.
"""

import asyncio

from workflows import Workflow, step
from workflows.events import Event, StartEvent, StopEvent


class Contado(Event):
    mensaje: str
    palabras: int


class Urgente(Event):
    mensaje: str


class Tranquilo(Event):
    mensaje: str
    palabras: int


class Aviso(Workflow):
    @step
    async def contar(self, ev: StartEvent) -> Contado:
        # TODO: devuelve un Contado con el mensaje y el número de palabras que tiene,
        # contando con len(mensaje.split()).
        raise NotImplementedError("Pendiente: cuenta las palabras en contar()")

    @step
    async def decidir(self, ev: Contado) -> Urgente | Tranquilo:
        # TODO: si el mensaje contiene "urgente" o "hoy" (sin distinguir mayúsculas),
        # devuelve Urgente con el mensaje; si no, Tranquilo con el mensaje y sus palabras.
        raise NotImplementedError("Pendiente: decide la rama en decidir()")

    @step
    async def contestar_urgente(self, ev: Urgente) -> StopEvent:
        return StopEvent(result=f"hoy: {ev.mensaje}")

    @step
    async def contestar_tranquilo(self, ev: Tranquilo) -> StopEvent:
        return StopEvent(result=f"en 48 h ({ev.palabras} palabras): {ev.mensaje}")


async def ejecutar() -> None:
    """Recorre el flujo de principio a fin, sin llamar a ningún modelo."""
    flujo = Aviso()
    contado = await flujo.contar(StartEvent(mensaje="Envío urgente por favor"))
    assert contado.palabras == 4, f"Contar ha dado {contado.palabras} palabras"
    assert isinstance(
        await flujo.decidir(contado), Urgente
    ), "Un mensaje con 'urgente' debería ir a la rama Urgente"
    tranquilo = await flujo.decidir(Contado(mensaje="¿Cuánto tarda a Baleares?", palabras=4))
    assert isinstance(tranquilo, Tranquilo), "Ese mensaje no es urgente"

    completo = Aviso(timeout=60)
    assert (await completo.run(mensaje="se ha roto, lo necesito hoy")).startswith("hoy:")
    assert (await completo.run(mensaje="¿Cuánto tarda a Baleares?")).startswith("en 48 h")
    print("Los dos pasos van por la rama que les toca.")


def comprobar() -> None:
    asyncio.run(ejecutar())


if __name__ == "__main__":
    comprobar()
    print("Práctica superada.")
