import asyncio

from workflows import Context, Workflow, step
from workflows.events import Event, StartEvent, StopEvent


class Buscado(Event):
    pass


class EnElObjeto(Workflow):
    @step
    async def buscar(self, ev: StartEvent) -> Buscado:
        self.mensaje = ev.mensaje  # un atributo del objeto, común a todas las peticiones
        await asyncio.sleep(0.2)  # aquí iría la búsqueda
        return Buscado()

    @step
    async def contestar(self, ev: Buscado) -> StopEvent:
        return StopEvent(result=self.mensaje)


class EnElEstado(Workflow):
    @step
    async def buscar(self, ctx: Context, ev: StartEvent) -> Buscado:
        await ctx.store.set("mensaje", ev.mensaje)  # propio de cada ejecución
        await asyncio.sleep(0.2)
        return Buscado()

    @step
    async def contestar(self, ctx: Context, ev: Buscado) -> StopEvent:
        return StopEvent(result=await ctx.store.get("mensaje"))


async def principal():
    mensajes = ["¿Hacéis envíos a Canarias?", "¿Se devuelven los calcetines?"]
    for flujo in (EnElObjeto(), EnElEstado()):
        print(type(flujo).__name__)
        contestadas = await asyncio.gather(*(flujo.run(mensaje=m) for m in mensajes))
        for pregunta, contestada in zip(mensajes, contestadas):
            print(f"  preguntó {pregunta!r:32} contestó sobre {contestada!r}")


asyncio.run(principal())
