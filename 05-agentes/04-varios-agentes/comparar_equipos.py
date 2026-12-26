import asyncio
import time

from llama_index.core import Settings
from llama_index.core.agent.workflow import ToolCall
from llama_index.core.callbacks import CallbackManager, TokenCountingHandler

from equipo import equipo, unico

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


async def medir(agente, pregunta, esperadas, contador):
    contador.reset_counts()
    inicio = time.perf_counter()
    handler = agente.run(pregunta)
    usadas = set()
    async for ev in handler.stream_events():
        if type(ev) is ToolCall and ev.tool_name != "handoff":
            usadas.add(ev.tool_name)
    await handler
    segundos = time.perf_counter() - inicio
    return usadas == esperadas, len(contador.llm_token_counts), segundos


async def principal():
    contador = TokenCountingHandler()
    Settings.callback_manager = CallbackManager([contador])
    formas = {"uno": unico(), "equipo": equipo()}
    totales = {nombre: [0, 0, 0.0] for nombre in formas}
    for pregunta, esperadas in PREGUNTAS:
        fila = f"{pregunta[:32]:32}"
        for nombre, agente in formas.items():
            medida = await medir(agente, pregunta, esperadas, contador)
            totales[nombre] = [t + m for t, m in zip(totales[nombre], medida)]
            marca = "ok" if medida[0] else "NO"
            fila += f" | {nombre} {marca} {medida[1]} llam. {medida[2]:4.1f} s"
        print(fila)
    for nombre, (aciertos, llamadas, segundos) in totales.items():
        print(f"TOTAL {nombre}: {aciertos} de 8, {llamadas} llamadas, "
              f"{segundos:.1f} s")


asyncio.run(principal())
