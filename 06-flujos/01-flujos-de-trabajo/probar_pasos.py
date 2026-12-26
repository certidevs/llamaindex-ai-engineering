import asyncio

from pasos import buscar, clasificar, redactar

MENSAJE = "¿Hacéis envíos a Canarias? ¿Cuánto sale?"


async def principal():
    print(await clasificar(MENSAJE))
    nodos = await buscar(MENSAJE)
    for n in nodos:
        print(round(n.score, 2), n.node.metadata["file_name"])
    print(await redactar(MENSAJE, nodos))


asyncio.run(principal())
