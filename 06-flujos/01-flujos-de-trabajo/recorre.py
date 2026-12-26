import asyncio
import csv
from collections import Counter
from pathlib import Path

from workflows.events import StepState, StepStateChanged

from urgentes import AtencionUrgentes

AQUI = Path(__file__).resolve().parent
DATOS = AQUI.parents[1] / "datos"

with (DATOS / "mensajes.csv").open(encoding="utf-8", newline="") as fichero:
    mensajes = {f["mensaje_id"]: f["texto"] for f in csv.DictReader(fichero)}

URGENTES = ["9", "16", "28", "32"]  # los marcó como urgentes una persona


async def principal():
    flujo = AtencionUrgentes(timeout=60)
    veces = Counter()
    for numero in URGENTES:
        handler = flujo.run(mensaje=mensajes[numero])
        async for ev in handler.stream_events(expose_internal=True):
            if isinstance(ev, StepStateChanged) and ev.step_state == StepState.RUNNING:
                veces[ev.name] += 1
        await handler
    for paso in ("clasificar_mensaje", "derivar", "buscar_normas", "redactar_respuesta"):
        print(f"{paso}: {veces[paso]} veces")


asyncio.run(principal())
