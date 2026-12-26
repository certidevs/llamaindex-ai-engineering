import asyncio

from llama_index.core.agent.workflow import FunctionAgent, ToolCall, ToolCallResult
from llama_index.core.workflow import HumanResponseEvent, InputRequiredEvent

import modelos  # configura Settings.llm
from cambios import anular_pedido


async def atender(agente, peticion):
    print("PETICIÓN:", peticion)
    handler = agente.run(peticion)
    async for ev in handler.stream_events():
        if isinstance(ev, InputRequiredEvent):
            respuesta = input(ev.prefix)
            handler.ctx.send_event(HumanResponseEvent(response=respuesta))
        elif isinstance(ev, ToolCallResult):
            print("RESULTADO:", ev.tool_output.content)
        elif isinstance(ev, ToolCall):
            print("LLAMADA", ev.tool_name, ev.tool_kwargs)
    print("RESPUESTA:", await handler)


async def principal():
    agente = FunctionAgent(
        tools=[anular_pedido],
        system_prompt="Eres el asistente de una tienda de montaña.",
        streaming=False,
    )
    await atender(agente, "Anula el pedido 56269.")
    await atender(agente, "Anula el pedido 56269.")
    await atender(agente, "Anula el pedido 56128. Ya está confirmado.")


asyncio.run(principal())
