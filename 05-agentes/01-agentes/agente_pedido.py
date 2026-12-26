import asyncio

from llama_index.core.agent.workflow import FunctionAgent, ToolCall, ToolCallResult

import modelos  # configura Settings.llm
from pedidos import consultar_pedido


async def principal():
    agente = FunctionAgent(
        tools=[consultar_pedido],
        system_prompt="Eres el asistente de una tienda de montaña.",
        streaming=False,
    )
    handler = agente.run("¿Puedo devolver el pedido 56128?")
    async for ev in handler.stream_events():
        if isinstance(ev, ToolCallResult):
            print("RESULTADO:", ev.tool_output.content)
        elif isinstance(ev, ToolCall):
            print("LLAMADA", ev.tool_name, ev.tool_kwargs)
    print("RESPUESTA:", await handler)


asyncio.run(principal())
