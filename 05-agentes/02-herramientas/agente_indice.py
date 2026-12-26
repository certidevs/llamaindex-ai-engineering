import asyncio
import json

from llama_index.core.agent.workflow import FunctionAgent, ToolCall
from llama_index.core.tools import QueryEngineTool

import modelos  # configura Settings.llm
from base import indice

normas = QueryEngineTool.from_defaults(
    indice.as_query_engine(similarity_top_k=5),
    name="normas",
    description="Normas de la tienda: plazos de devolución, envíos y garantía.",
)
esquema = normas.metadata.to_openai_tool()["function"]
print(json.dumps(esquema, ensure_ascii=False))


async def principal():
    agente = FunctionAgent(
        tools=[normas],
        system_prompt="Eres el asistente de una tienda de montaña.",
        streaming=False,
    )
    handler = agente.run("¿Cuánto cuesta devolver unas botas?")
    async for ev in handler.stream_events():
        if type(ev) is ToolCall:
            print("LLAMADA", ev.tool_name, ev.tool_kwargs)
    print("RESPUESTA:", await handler)


asyncio.run(principal())
