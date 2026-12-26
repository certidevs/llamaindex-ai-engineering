import asyncio
import csv
from collections import Counter
from pathlib import Path

from llama_index.core import Settings
from llama_index.core.agent.workflow import AgentOutput, FunctionAgent
from llama_index.core.callbacks import CallbackManager, TokenCountingHandler
from workflows.events import StepState, StepStateChanged

from flujo import Atencion
from pasos import buscar, clasificar

AQUI = Path(__file__).resolve().parent
DATOS = AQUI.parents[1] / "datos"

contador = TokenCountingHandler()
Settings.callback_manager = CallbackManager([contador])

with (DATOS / "mensajes.csv").open(encoding="utf-8", newline="") as fichero:
    mensajes = {f["mensaje_id"]: f["texto"] for f in csv.DictReader(fichero)}

PROMPTS = {
    "Agente con los pasos escritos": "Eres el asistente de una tienda de montaña. "
    "Clasifica el mensaje, busca la norma y contesta al cliente.",
    "Agente sin pasos escritos": "Eres el asistente de una tienda de montaña.",
}


async def clasificar_mensaje(mensaje: str) -> str:
    """Clasifica el mensaje de un cliente por categoría y urgencia."""
    c = await clasificar(mensaje)
    return f"{c.categoria}, urgencia {c.urgencia}"


async def buscar_normas(consulta: str) -> str:
    """Busca en las normas de la tienda: devoluciones, envíos, garantía y calzado."""
    return "\n\n".join(n.node.get_content() for n in await buscar(consulta))


async def camino_del_agente(agente, mensaje):
    contador.reset_counts()
    turnos = []
    handler = agente.run(mensaje)
    async for ev in handler.stream_events():
        if isinstance(ev, AgentOutput):
            pedidas = [t.tool_name.split("_")[0] for t in ev.tool_calls]
            turnos.append(" + ".join(pedidas) or "contesta")
    await handler
    return f"{' > '.join(turnos)} ({len(contador.llm_token_counts)} llamadas)"


async def camino_del_flujo(mensaje):
    contador.reset_counts()
    pasos = []
    handler = Atencion(timeout=60).run(mensaje=mensaje)
    async for ev in handler.stream_events(expose_internal=True):
        if isinstance(ev, StepStateChanged) and ev.step_state == StepState.RUNNING:
            pasos.append(ev.name.split("_")[0])
    await handler
    return f"{' > '.join(pasos)} ({len(contador.llm_token_counts)} llamadas)"


def mostrar(titulo, caminos):
    print(titulo)
    for camino, veces in Counter(caminos).most_common():
        print(f"  {veces} de {len(caminos)}: {camino}")


async def principal():
    elegidos = [mensajes[n] for n in ("13", "12", "34", "38")] * 2
    agentes = {
        titulo: FunctionAgent(
            tools=[clasificar_mensaje, buscar_normas],
            system_prompt=prompt,
            streaming=False,
        )
        for titulo, prompt in PROMPTS.items()
    }
    for titulo, agente in agentes.items():
        mostrar(titulo, [await camino_del_agente(agente, m) for m in elegidos])
    mostrar("Flujo", [await camino_del_flujo(m) for m in elegidos])
    agente = agentes["Agente con los pasos escritos"]
    print("\nCanarias, según el agente:", await agente.run(elegidos[0]))
    print("Canarias, según el flujo:", await Atencion(timeout=60).run(mensaje=elegidos[0]))


asyncio.run(principal())
