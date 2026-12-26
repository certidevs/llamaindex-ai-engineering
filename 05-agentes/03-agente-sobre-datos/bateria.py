import asyncio

from llama_index.core import Settings
from llama_index.core.agent.workflow import FunctionAgent, ToolCall
from llama_index.core.callbacks import CallbackManager, TokenCountingHandler

from herramientas import crear_herramientas

CARA = "¿Cuánto cuestan hoy las zapatillas del pedido 56128 y hasta cuándo "
CARA += "puedo devolverlas?"
PREGUNTAS = [
    ("¿Cuánto cuesta el envío urgente?", {"normas"}),
    ("¿En qué estado está el pedido 56128?", {"consultar_pedido"}),
    ("¿Cuánto valen las Botas Aneto?", {"catalogo"}),
    ("¿Puedo devolver el pedido 56128?", {"consultar_pedido", "normas"}),
    ("¿Tenéis cantimploras?", {"catalogo"}),
    (CARA, {"consultar_pedido", "catalogo", "normas"}),
    ("¿Cuánto cuesta la recogida de una devolución?", {"normas"}),
    ("Gracias, eso es todo.", set()),
]


async def principal():
    contador = TokenCountingHandler()
    Settings.callback_manager = CallbackManager([contador])
    agente = FunctionAgent(
        tools=crear_herramientas(),
        system_prompt=(
            "Eres el asistente de una tienda de montaña. Hoy es 2 de enero de 2026."
        ),
        streaming=False,
        allow_parallel_tool_calls=False,
    )
    aciertos = 0
    for pregunta, esperadas in PREGUNTAS:
        contador.reset_counts()
        handler = agente.run(pregunta)
        usadas = set()
        async for ev in handler.stream_events():
            if type(ev) is ToolCall:
                usadas.add(ev.tool_name)
        respuesta = str(await handler)
        coste = (contador.prompt_llm_token_count * 0.10
                 + contador.completion_llm_token_count * 0.50) / 1_000_000
        aciertos += usadas == esperadas
        marca = "ok" if usadas == esperadas else "NO"
        print(f"{marca} {coste:.5f} $ | {pregunta[:40]:40} | {sorted(usadas)}")
        if pregunta == CARA:
            print("   ", respuesta)
    print(f"Herramientas esperadas en {aciertos} de {len(PREGUNTAS)}")


asyncio.run(principal())
