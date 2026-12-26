"""Práctica 2 (resuelta). Un reintento con tope y su estado.

Cuando la búsqueda no encuentra nada conviene reescribir la consulta y probar otra vez, pero un
bucle sin tope se come el tiempo y la clave. Aquí decides cuándo se vuelve a intentar y cuándo se
pasa el mensaje a una persona, contando los intentos en el estado del flujo.

Resuélvela y ejecútala desde la raíz del repositorio:

    uv run python 06-flujos/practicas/practica_2.py

Termina en `comprobar()`, que falla mientras quede algún paso sin resolver.
"""

import asyncio

from pydantic import BaseModel
from workflows import Context, Workflow, step
from workflows.events import Event, StartEvent, StopEvent

NODOS = {
    "envios": ["plazos de envío", "precio del envío"],
    "garantia": ["la garantía dura dos años"],
}


class Estado(BaseModel):
    base: str = ""
    consulta: str = ""
    intentos: int = 0


class Buscar(Event):
    consulta: str


class Encontrado(Event):
    consulta: str
    nodos: list[str]


class Malo(Event):
    falta: str


class Reintentar(Event):
    consulta: str


class Buscador(Workflow):
    tope = 3

    @step
    async def empezar(self, ctx: Context[Estado], ev: StartEvent) -> Buscar:
        await ctx.store.set("base", ev.consulta)
        await ctx.store.set("consulta", ev.consulta)
        await ctx.store.set("intentos", 0)
        return Buscar(consulta=ev.consulta)

    @step
    async def buscar(self, ctx: Context[Estado], ev: Buscar) -> Encontrado | Malo:
        consulta = await ctx.store.get("consulta")
        nodos = NODOS.get(consulta, [])
        if not nodos:
            return Malo(falta=f"nada sobre {consulta}")
        return Encontrado(consulta=consulta, nodos=nodos)

    @step
    async def decidir(
        self, ctx: Context[Estado], ev: Encontrado | Malo
    ) -> StopEvent | Reintentar:
        if isinstance(ev, Encontrado):
            return StopEvent(result=f"respuesta: {ev.nodos[0]}")
        if await ctx.store.get("intentos") >= self.tope:
            return StopEvent(result=f"UNA PERSONA: {ev.falta}")
        async with ctx.store.edit_state() as estado:
            estado.intentos += 1
        return Reintentar(consulta=await ctx.store.get("consulta"))

    @step
    async def reescribir(self, ctx: Context[Estado], ev: Reintentar) -> Buscar:
        consulta = f"{await ctx.store.get('base')} norma"
        await ctx.store.set("consulta", consulta)
        return Buscar(consulta=consulta)


async def ejecutar() -> None:
    flujo = Buscador(timeout=60)
    assert await flujo.run(consulta="envios") == "respuesta: plazos de envío"

    handler = flujo.run(consulta="calcetines")
    salida = await handler
    assert salida.startswith("UNA PERSONA:"), f"Debería pasarse a una persona: {salida}"
    intentos = await handler.ctx.store.get("intentos")
    assert intentos == 3, f"Han contado {intentos} intentos, se esperaban 3"
    consulta = await handler.ctx.store.get("consulta")
    assert consulta == "calcetines norma", f"Última consulta: {consulta!r}"
    print("El bucle para en el tope y la consulta se reescribe.")


def comprobar() -> None:
    asyncio.run(ejecutar())


if __name__ == "__main__":
    comprobar()
    print("Práctica superada.")
