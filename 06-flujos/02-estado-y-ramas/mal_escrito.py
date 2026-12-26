import asyncio

from pydantic import BaseModel
from workflows import Context, Workflow, step
from workflows.events import StartEvent, StopEvent


class Estado(BaseModel):
    reintentos: int = 0


class SinForma(Workflow):
    @step
    async def contar(self, ctx: Context, ev: StartEvent) -> StopEvent:
        await ctx.store.set("reintentos", 1)
        return StopEvent(result=await ctx.store.get("reintento", default=0))


class ConForma(Workflow):
    @step
    async def contar(self, ctx: Context[Estado], ev: StartEvent) -> StopEvent:
        async with ctx.store.edit_state() as estado:
            estado.reintento += 1
        return StopEvent(result=estado.reintentos)


async def principal():
    print("Sin forma, leo 'reintento':", await SinForma().run())
    try:
        await ConForma().run()
    except AttributeError as error:
        print(f"Con forma: {type(error).__name__}: {error}")


asyncio.run(principal())
