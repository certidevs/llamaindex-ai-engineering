import asyncio

from workflows import Context

from ramas import AtencionRamas, Valorado

CASOS = [("redactar", 0), ("buscar", 0), ("buscar", 2), ("preguntar", 0)]


async def principal():
    flujo = AtencionRamas()
    for decision, reintentos in CASOS:
        ctx = Context(flujo)
        await ctx.store.set("reintentos", reintentos)
        evento = Valorado(decision=decision, falta="precio de grupo", nodos=[])
        salida = await flujo.decidir(ctx, evento)
        nombre = getattr(salida, "result", type(salida).__name__)
        print(f"{decision:9} con {reintentos} reintentos -> {nombre}")


asyncio.run(principal())
