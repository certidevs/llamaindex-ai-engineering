import asyncio

from equipo import equipo, unico

AVISO = "Del 2 al 6 de enero el calzado tiene un 20 % de descuento sobre el catálogo."


async def principal():
    for nombre, crear in (("uno", unico), ("equipo", equipo)):
        agente = crear(AVISO)
        respuesta = await agente.run("¿Cuánto cuestan hoy las Botas Aneto?")
        print(f"{nombre}: {respuesta}")


asyncio.run(principal())
