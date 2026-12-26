"""Práctica 3. Un agente con un modelo de mentira.

Un agente se prueba sin gastar saldo: se le pone un modelo de mentira que pide las llamadas que
tú digas y, cuando se acaban, redacta con lo último que le devolvieron las herramientas. Así se
comprueba qué herramientas usa un agente y en qué orden, que es lo que hay que mirar antes de
cambiar el prompt.

Resuélvela y ejecútala desde la raíz del repositorio:

    uv run python 05-agentes/practicas/practica_3.py

Termina en `comprobar()`, que falla mientras quede alguna función sin resolver.
"""

import asyncio
import csv
from pathlib import Path

from llama_index.core.agent.workflow import FunctionAgent, ToolCall
from llama_index.core.base.llms.types import ChatMessage, MessageRole, ToolCallBlock
from llama_index.core.llms.mock import MockFunctionCallingLLM

FIN = "Eso es todo lo que tengo."


def datos() -> Path:
    for carpeta in Path(__file__).resolve().parents:
        if (carpeta / "datos" / "politicas").is_dir():
            return carpeta / "datos"
    raise FileNotFoundError("No hay datos: ejecuta antes uv run python datos/descargar.py")


def estado_pedido(pedido_id: str) -> str:
    """Estado, fecha de compra y total de un pedido de la tienda, por su número."""
    with (datos() / "pedidos.csv").open(encoding="utf-8", newline="") as fichero:
        for fila in csv.DictReader(fichero):
            if fila["pedido_id"] == str(pedido_id):
                return (
                    f"El pedido {pedido_id} está {fila['estado']}, "
                    f"comprado el {fila['fecha'][:10]}, total {fila['total']} euros."
                )
    return f"El pedido {pedido_id} no consta."


def precio_producto(producto: str) -> str:
    """Precio y categoría de un producto del catálogo, por su nombre."""
    with (datos() / "productos.csv").open(encoding="utf-8", newline="") as fichero:
        for fila in csv.DictReader(fichero):
            if fila["producto"].lower() == producto.lower():
                return f"{fila['producto']}: categoría {fila['categoria']}, {fila['precio']} euros."
    return f"No consta el producto {producto}."


def modelo_de_mentira(plan):
    """Un modelo que pide las llamadas de `plan`, una por ronda, y cuando se acaban redacta."""
    restantes = list(plan)

    def responder(mensajes, **kwargs):
        if not restantes:
            # Sin llamadas pendientes redacta con lo último que le devolvieron las herramientas.
            resultados = [
                mensaje.content
                for mensaje in mensajes
                if mensaje.role == MessageRole.TOOL and mensaje.content
            ]
            return ChatMessage(
                role=MessageRole.ASSISTANT,
                content=resultados[-1] if resultados else FIN,
            )
        nombre, parametros = restantes.pop(0)
        return ChatMessage(
            role=MessageRole.ASSISTANT,
            blocks=[
                ToolCallBlock(
                    tool_call_id=f"mentira-{len(plan) - len(restantes)}",
                    tool_name=nombre,
                    tool_kwargs=parametros,
                )
            ],
        )

    return MockFunctionCallingLLM(response_generator=responder, is_chat_model=True)


async def ejecutar(pregunta, plan):
    """Devuelve las herramientas que usó el agente y la respuesta final."""
    # TODO: crea un FunctionAgent con las herramientas estado_pedido y precio_producto, el prompt
    # de sistema "Eres el asistente de una tienda de montaña.", streaming=False y
    # llm=modelo_de_mentira(plan); ejecuta la pregunta, recorre sus eventos con
    # stream_events(), guarda el nombre de cada ToolCall y devuelve (nombres, respuesta), donde
    # la respuesta es el texto del handler una vez esperada con await.
    raise NotImplementedError("Pendiente: ejecuta el agente en ejecutar()")


def comprobar() -> None:
    usadas, respuesta = asyncio.run(ejecutar("¿En qué estado está el pedido 56128?", []))
    assert usadas == [], f"Sin llamadas en el plan no debería llamar a nada: {usadas}"
    assert respuesta == FIN, f"Debería redactar el final del guion: {respuesta}"

    plan = [("estado_pedido", {"pedido_id": "56128"})]
    usadas, respuesta = asyncio.run(ejecutar("¿En qué estado está el pedido 56128?", plan))
    assert usadas == ["estado_pedido"], f"Debería llamar una vez: {usadas}"
    assert "56128" in respuesta, f"La respuesta no sale de la herramienta: {respuesta}"

    plan = [
        ("estado_pedido", {"pedido_id": "56128"}),
        ("precio_producto", {"producto": "Botas Aneto"}),
    ]
    usadas, respuesta = asyncio.run(ejecutar("¿Y cuánto valen sus botas?", plan))
    assert usadas == ["estado_pedido", "precio_producto"], (
        f"El orden de las llamadas se ha perdido: {usadas}"
    )
    assert "129.9" in respuesta, f"La respuesta no trae el precio: {respuesta}"

    repetido = [("estado_pedido", {"pedido_id": "56128"})] * 2
    usadas, _ = asyncio.run(ejecutar("Repítelo.", repetido))
    assert usadas == ["estado_pedido", "estado_pedido"], (
        f"Debería repetir la llamada dos veces: {usadas}"
    )


if __name__ == "__main__":
    comprobar()
    print("Práctica superada.")
