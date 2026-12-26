import asyncio
import json

from llama_index.core.agent.workflow import FunctionAgent, ToolCall
from llama_index.tools.mcp import BasicMCPClient, McpToolSpec

import modelos  # configura Settings.llm

PREGUNTA = "¿Qué estado tiene el pedido 56128?"


async def principal():
    cliente = BasicMCPClient("uv", args=["run", "python", "servidor_mcp.py"])
    herramientas = await McpToolSpec(client=cliente).to_tool_list_async()
    for herramienta in herramientas:
        esquema = herramienta.metadata.to_openai_tool()["function"]
        print(json.dumps(esquema, ensure_ascii=False))
    agente = FunctionAgent(
        tools=herramientas,
        system_prompt="Eres el asistente de una tienda de montaña.",
        streaming=False,
    )
    handler = agente.run(PREGUNTA)
    async for ev in handler.stream_events():
        if type(ev) is ToolCall:
            print("LLAMADA", ev.tool_name, ev.tool_kwargs)
    print("RESPUESTA:", await handler)


asyncio.run(principal())
