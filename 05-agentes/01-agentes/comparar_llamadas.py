import asyncio

from llama_index.core import Settings
from llama_index.core.agent.workflow import FunctionAgent
from llama_index.core.callbacks import CallbackManager, TokenCountingHandler
from llama_index.core.tools import QueryEngineTool

import modelos  # configura Settings.llm
from base import indice
from pedidos import consultar_pedido

contador = TokenCountingHandler()
Settings.callback_manager = CallbackManager([contador])
motor = indice.as_query_engine(similarity_top_k=5)
normas = QueryEngineTool.from_defaults(
    motor,
    name="normas",
    description="Normas de la tienda: plazos de devolución, envíos y garantía.",
)
agente = FunctionAgent(
    tools=[consultar_pedido, normas],
    system_prompt=(
        "Eres el asistente de una tienda de montaña. Hoy es 2 de enero de 2026."
    ),
    streaming=False,
)


async def principal():
    for pregunta in ("¿Cuánto cuesta devolver unas botas?",
                     "¿Puedo devolver el pedido 56128?"):
        print("PREGUNTA:", pregunta)
        contador.reset_counts()
        respuesta = await motor.aquery(pregunta)
        print("  motor, llamadas:", len(contador.llm_token_counts), "|", respuesta)
        contador.reset_counts()
        respuesta = await agente.run(pregunta)
        print("  agente, llamadas:", len(contador.llm_token_counts), "|", respuesta)


asyncio.run(principal())
