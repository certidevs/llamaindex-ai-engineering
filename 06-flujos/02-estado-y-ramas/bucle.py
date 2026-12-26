import asyncio

from workflows.errors import WorkflowTimeoutError

from ramas import AtencionRamas, mensajes


async def principal():
    flujo = AtencionRamas(timeout=15)
    flujo.tope = 1000
    handler = flujo.run(mensaje=mensajes["26"])
    try:
        await handler
    except WorkflowTimeoutError as error:
        print(f"{type(error).__name__}: {error}")
    reintentos = await handler.ctx.store.get("reintentos")
    print(f"{reintentos} reintentos, con dos llamadas al modelo cada uno")


asyncio.run(principal())
