import asyncio

from llama_index.core.agent.workflow import FunctionAgent
from llama_index.core.memory import Memory

import modelos  # configura Settings.llm
from pedidos import consultar_pedido


async def principal():
    agente = FunctionAgent(
        tools=[consultar_pedido],
        system_prompt="Eres el asistente de una tienda de montaña.",
        streaming=False,
    )
    memoria = Memory.from_defaults(session_id="mostrador", token_limit=8000)
    for pregunta in ("¿En qué estado está el pedido 56128?", "¿Y cuánto costó?"):
        print("PREGUNTA:", pregunta)
        print("  RESPUESTA:", await agente.run(pregunta, memory=memoria))
    mensajes = await memoria.aget()
    print("Memoria:", ", ".join(m.role.value for m in mensajes))
    print("SIN MEMORIA:", await agente.run("¿Y cuánto costó?"))


asyncio.run(principal())
