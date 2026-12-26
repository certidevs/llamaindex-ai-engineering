from workflows import step
from workflows.events import Event, StartEvent, StopEvent

from flujo import Atencion, Clasificado
from pasos import clasificar


class Urgente(Event):
    mensaje: str


class AtencionUrgentes(Atencion):
    @step
    async def clasificar_mensaje(self, ev: StartEvent) -> Clasificado | Urgente:
        c = await clasificar(ev.mensaje)
        if c.urgencia == "alta":
            return Urgente(mensaje=ev.mensaje)
        return Clasificado(mensaje=ev.mensaje, categoria=c.categoria, urgencia=c.urgencia)

    @step
    async def derivar(self, ev: Urgente) -> StopEvent:
        return StopEvent(result="Pasa a una persona del equipo")
