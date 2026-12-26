import asyncio

from llama_index.core.schema import NodeWithScore
from workflows import Workflow, step
from workflows.events import Event, StartEvent, StopEvent

from pasos import buscar, clasificar, redactar


class Clasificado(Event):
    mensaje: str
    categoria: str
    urgencia: str


class Encontrado(Event):
    mensaje: str
    nodos: list[NodeWithScore]


class Atencion(Workflow):
    @step
    async def clasificar_mensaje(self, ev: StartEvent) -> Clasificado:
        c = await clasificar(ev.mensaje)
        return Clasificado(mensaje=ev.mensaje, categoria=c.categoria, urgencia=c.urgencia)

    @step
    async def buscar_normas(self, ev: Clasificado) -> Encontrado:
        return Encontrado(mensaje=ev.mensaje, nodos=await buscar(ev.mensaje))

    @step
    async def redactar_respuesta(self, ev: Encontrado) -> StopEvent:
        return StopEvent(result=await redactar(ev.mensaje, ev.nodos))


async def principal():
    flujo = Atencion(timeout=60, verbose=True)
    respuesta = await flujo.run(mensaje="¿Hacéis envíos a Canarias? ¿Cuánto sale?")
    print("RESPUESTA:", respuesta)


if __name__ == "__main__":
    asyncio.run(principal())
