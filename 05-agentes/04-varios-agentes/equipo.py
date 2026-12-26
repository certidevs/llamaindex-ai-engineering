from llama_index.core.agent.workflow import AgentWorkflow, FunctionAgent
from llama_index.core.tools import QueryEngineTool

import modelos  # configura Settings.llm
from indices import indice_politicas, indice_productos
from pedidos import consultar_pedido

PROMPT = "Eres el asistente de una tienda de montaña. Hoy es 2 de enero de 2026."


def normas():
    return QueryEngineTool.from_defaults(
        indice_politicas.as_query_engine(similarity_top_k=3),
        name="normas",
        description="Normas de la tienda: plazos de devolución, envíos y garantía.",
    )


def catalogo():
    return QueryEngineTool.from_defaults(
        indice_productos.as_query_engine(similarity_top_k=3),
        name="catalogo",
        description=(
            "Catálogo: categoría y precio actual de cada producto. "
            "Busca solo por el nombre del producto."
        ),
    )


def unico(aviso=""):
    return FunctionAgent(
        tools=[normas(), catalogo(), consultar_pedido],
        system_prompt=f"{PROMPT} {aviso}",
        streaming=False,
        allow_parallel_tool_calls=False,
    )


def equipo(aviso=""):
    pedidos = FunctionAgent(
        name="pedidos",
        description="Pedidos y normas: estado, devoluciones, envíos y garantía.",
        tools=[consultar_pedido, normas()],
        system_prompt=(
            f"{PROMPT} {aviso} Si necesitas el precio o la categoría de un "
            "producto, pasa la conversación al agente productos."
        ),
        can_handoff_to=["productos"],
        streaming=False,
        allow_parallel_tool_calls=False,
    )
    productos = FunctionAgent(
        name="productos",
        description="Catálogo: categoría y precio de cada producto.",
        tools=[catalogo()],
        system_prompt=f"{PROMPT} Atiendes las consultas sobre el catálogo.",
        can_handoff_to=["pedidos"],
        streaming=False,
    )
    return AgentWorkflow(agents=[pedidos, productos], root_agent="pedidos")
