import json
from pathlib import Path

from llama_index.core.workflow import Context, HumanResponseEvent, InputRequiredEvent

from pedidos import leer

AQUI = Path(__file__).resolve().parent
DATOS = AQUI.parents[1] / "datos"


async def anular_pedido(ctx: Context, pedido_id: str) -> str:
    """Anula un pedido de la tienda, si todavía se está preparando."""
    estados = {p["pedido_id"]: p["estado"] for p in leer("pedidos.csv")}
    if estados.get(pedido_id) != "Preparando":
        estado = estados.get(pedido_id, "inexistente")
        return f"No se puede anular: el pedido {pedido_id} está {estado}."
    respuesta = await ctx.wait_for_event(
        HumanResponseEvent,
        waiter_id=f"anular-{pedido_id}",
        waiter_event=InputRequiredEvent(prefix=f"¿Anular el pedido {pedido_id}? (s/n) "),
    )
    if respuesta.response.strip().lower() != "s":
        return "No se ha autorizado. El pedido no cambia."
    registro = {"pedido_id": pedido_id, "cambio": "anulado"}
    with (DATOS / "cambios.jsonl").open("a", encoding="utf-8") as fichero:
        fichero.write(json.dumps(registro) + "\n")
    return f"El pedido {pedido_id} queda anulado."
