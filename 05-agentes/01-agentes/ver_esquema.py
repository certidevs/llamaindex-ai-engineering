import asyncio
import json

from llama_index.core.agent.workflow import AgentInput, FunctionAgent
from llama_index.core.tools import FunctionTool

import modelos  # configura Settings.llm
from pedidos import consultar_pedido

herramienta = FunctionTool.from_defaults(consultar_pedido)
esquema = herramienta.metadata.to_openai_tool()["function"]
print(json.dumps(esquema, indent=2, ensure_ascii=False))


async def principal():
    agente = FunctionAgent(
        tools=[consultar_pedido],
        system_prompt="Eres el asistente de una tienda de montaña.",
        streaming=False,
    )
    handler = agente.run("¿Puedo devolver el pedido 56128?")
    rondas = 0
    async for ev in handler.stream_events():
        if isinstance(ev, AgentInput):
            rondas += 1
            if rondas == 2:
                for mensaje in ev.input:
                    if mensaje.content:
                        print(mensaje.role.value, "->", mensaje.content)
                    else:
                        llamada = mensaje.blocks[0]
                        print(mensaje.role.value, "->", llamada.tool_name,
                              llamada.tool_kwargs)
    await handler


asyncio.run(principal())
