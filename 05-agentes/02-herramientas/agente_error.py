import asyncio

from llama_index.core.agent.workflow import FunctionAgent, ToolCall, ToolCallResult

import modelos  # configura Settings.llm
from pedidos_cliente import pedidos_de_cliente


async def principal():
    agente = FunctionAgent(
        tools=[pedidos_de_cliente],
        system_prompt="Eres el asistente de una tienda de montaña.",
        streaming=False,
    )
    handler = agente.run("¿Qué pedidos tiene Sofia Marin?")
    async for ev in handler.stream_events():
        if isinstance(ev, ToolCallResult):
            print("RESULTADO:", ev.tool_output.content)
        elif isinstance(ev, ToolCall):
            print("LLAMADA", ev.tool_name, ev.tool_kwargs)
    print("RESPUESTA:", await handler)


asyncio.run(principal())
