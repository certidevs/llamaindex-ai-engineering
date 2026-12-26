import asyncio

from llama_index.core.agent.workflow import FunctionAgent

import modelos  # configura Settings.llm
from pedidos import consultar_pedido


async def principal():
    agente = FunctionAgent(
        tools=[consultar_pedido],
        system_prompt="Eres el asistente de una tienda de montaña.",
        streaming=False,
        verbose=True,
    )
    await agente.run("¿Puedo devolver el pedido 56128?")


asyncio.run(principal())
