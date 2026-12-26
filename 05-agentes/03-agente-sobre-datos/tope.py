import asyncio

from llama_index.core.agent.workflow import FunctionAgent
from llama_index.core.workflow import WorkflowRuntimeError

from herramientas import crear_herramientas

PREGUNTA = "¿Cuánto cuestan hoy las zapatillas del pedido 56128 y hasta cuándo "
PREGUNTA += "puedo devolverlas?"

async def principal():
    agente = FunctionAgent(
        tools=crear_herramientas(),
        system_prompt="Eres el asistente de una tienda de montaña.",
        streaming=False,
        allow_parallel_tool_calls=False,
    )
    try:
        await agente.run(PREGUNTA, max_iterations=2)
    except WorkflowRuntimeError as error:
        print("Sin respuesta:", str(error).split("!")[0])
    respuesta = await agente.run(
        PREGUNTA, max_iterations=2, early_stopping_method="generate"
    )
    print("Con generate:", respuesta)


asyncio.run(principal())
