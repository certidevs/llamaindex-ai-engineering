import asyncio

from llama_index.core.agent.workflow import FunctionAgent, ToolCallResult
from llama_index.core.tools import QueryEngineTool

import modelos  # configura Settings.llm
from indices import indice_politicas, indice_productos

herramientas = [
    QueryEngineTool.from_defaults(
        indice_politicas.as_query_engine(similarity_top_k=3),
        description="Normas de la tienda: devoluciones, envíos y garantía.",
    ),
    QueryEngineTool.from_defaults(
        indice_productos.as_query_engine(similarity_top_k=3),
        description="Catálogo: categoría y precio de cada producto.",
    ),
]
print([h.metadata.name for h in herramientas])


async def principal():
    agente = FunctionAgent(
        tools=herramientas,
        system_prompt="Eres el asistente de una tienda de montaña.",
        streaming=False,
    )
    handler = agente.run("¿Cuánto cuesta el envío urgente?")
    async for ev in handler.stream_events():
        if isinstance(ev, ToolCallResult):
            primero = ev.tool_output.raw_output.source_nodes[0]
            print("BUSCÓ EN:", primero.text.replace("\n", " "))
    print("RESPUESTA:", await handler)


asyncio.run(principal())
