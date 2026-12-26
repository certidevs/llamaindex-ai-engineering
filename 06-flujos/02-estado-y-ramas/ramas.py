import asyncio
import csv
from pathlib import Path

from llama_index.core.schema import NodeWithScore
from pydantic import BaseModel
from workflows import Context, Workflow, step
from workflows.events import Event, StartEvent, StopEvent

from base import buscar, redactar, reescribir, valorar

AQUI = Path(__file__).resolve().parent
DATOS = AQUI.parents[1] / "datos"


class Estado(BaseModel):
    mensaje: str = ""
    reintentos: int = 0


class Buscar(Event):
    consulta: str


class Encontrado(Event):
    consulta: str
    nodos: list[NodeWithScore]


class Valorado(Event):
    decision: str
    falta: str
    nodos: list[NodeWithScore]


class Reintentar(Event):
    falta: str


class Redactar(Event):
    nodos: list[NodeWithScore]


class AtencionRamas(Workflow):
    tope = 2

    @step
    async def empezar(self, ctx: Context[Estado], ev: StartEvent) -> Buscar:
        await ctx.store.set("mensaje", ev.mensaje)
        return Buscar(consulta=ev.mensaje)

    @step
    async def buscar_normas(self, ev: Buscar) -> Encontrado:
        return Encontrado(consulta=ev.consulta, nodos=await buscar(ev.consulta))

    @step
    async def valorar_fragmentos(self, ctx: Context[Estado], ev: Encontrado) -> Valorado:
        v = await valorar(await ctx.store.get("mensaje"), ev.nodos)
        nota = ev.nodos[0].score
        print(f"  nota {nota:.2f} -> {v.decision:9} buscando: {ev.consulta[:45]}")
        return Valorado(decision=v.decision, falta=v.falta, nodos=ev.nodos)

    @step
    async def decidir(
        self, ctx: Context[Estado], ev: Valorado
    ) -> Redactar | Reintentar | StopEvent:
        if ev.decision == "redactar":
            return Redactar(nodos=ev.nodos)
        if ev.decision == "preguntar":
            return StopEvent(result=f"PREGUNTAR: {ev.falta}")
        if await ctx.store.get("reintentos") >= self.tope:
            return StopEvent(result=f"UNA PERSONA: {ev.falta}")
        async with ctx.store.edit_state() as estado:
            estado.reintentos += 1
        return Reintentar(falta=ev.falta)

    @step
    async def reescribir_consulta(self, ctx: Context[Estado], ev: Reintentar) -> Buscar:
        mensaje = await ctx.store.get("mensaje")
        return Buscar(consulta=await reescribir(mensaje, ev.falta))

    @step
    async def redactar_respuesta(self, ctx: Context[Estado], ev: Redactar) -> StopEvent:
        mensaje = await ctx.store.get("mensaje")
        return StopEvent(result=await redactar(mensaje, ev.nodos))


with (DATOS / "mensajes.csv").open(encoding="utf-8", newline="") as fichero:
    mensajes = {f["mensaje_id"]: f["texto"] for f in csv.DictReader(fichero)}


async def principal():
    for numero in ("13", "11", "30", "26"):
        print(f"Mensaje {numero}: {mensajes[numero][:60]}")
        salida = await AtencionRamas(timeout=60).run(mensaje=mensajes[numero])
        print(f"  {salida[:92]}")


if __name__ == "__main__":
    asyncio.run(principal())
