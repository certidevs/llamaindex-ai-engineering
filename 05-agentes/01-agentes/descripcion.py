import asyncio

from llama_index.core.agent.workflow import FunctionAgent, ToolCall
from llama_index.core.tools import FunctionTool

import modelos  # configura Settings.llm
from pedidos import consultar_pedido


def f(x):
    return consultar_pedido(x)


async def probar(funcion):
    agente = FunctionAgent(
        tools=[funcion],
        system_prompt="Eres el asistente de una tienda de montaña.",
        streaming=False,
    )
    descripcion = FunctionTool.from_defaults(funcion).metadata.description
    print("El modelo lee:", descripcion.replace("\n", " "))
    handler = agente.run("¿Puedo devolver el pedido 56128?")
    llamadas = []
    async for ev in handler.stream_events():
        if type(ev) is ToolCall:
            llamadas.append(ev.tool_name)
    print("  Llamadas:", llamadas or "ninguna")
    print("  Respuesta:", await handler)


async def principal():
    await probar(f)
    await probar(consultar_pedido)


asyncio.run(principal())
