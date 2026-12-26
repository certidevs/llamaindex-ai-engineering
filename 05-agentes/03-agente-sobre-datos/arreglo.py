import asyncio

from llama_index.core.agent.workflow import FunctionAgent, ToolCall
from llama_index.core.tools import QueryEngineTool

import modelos  # configura Settings.llm
from indices import indice_politicas, indice_productos

VAGAS = ("Información de la tienda.", "Información de la tienda.")
PRECISAS = (
    "Normas de la tienda: plazos de devolución, envíos y garantía.",
    "Catálogo: categoría y precio actual de cada producto. "
    "Busca solo por el nombre del producto.",
)


async def probar(titulo, descripciones):
    print(titulo)
    herramientas = [
        QueryEngineTool.from_defaults(
            indice.as_query_engine(similarity_top_k=3),
            name=f"fuente_{numero}",
            description=descripcion,
        )
        for numero, (indice, descripcion) in enumerate(
            zip((indice_politicas, indice_productos), descripciones), start=1
        )
    ]
    agente = FunctionAgent(
        tools=herramientas,
        system_prompt="Eres el asistente de una tienda de montaña.",
        streaming=False,
    )
    for pregunta in ("¿Cuánto cuesta el envío urgente?",
                     "¿Cuánto valen las Botas Aneto?"):
        handler = agente.run(pregunta)
        usadas = []
        async for ev in handler.stream_events():
            if type(ev) is ToolCall:
                usadas.append(ev.tool_name)
        respuesta = str(await handler).replace("\n", " ")
        print(f"  {pregunta}\n    {usadas} | {respuesta}")


async def principal():
    await probar("Descripciones iguales y vagas:", VAGAS)
    await probar("Descripciones precisas:", PRECISAS)


asyncio.run(principal())
