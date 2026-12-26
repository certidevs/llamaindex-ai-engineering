from llama_index.core.tools import QueryEngineTool

import modelos  # configura Settings.llm
from indices import indice_politicas, indice_productos
from pedidos import consultar_pedido


def crear_herramientas():
    normas = QueryEngineTool.from_defaults(
        indice_politicas.as_query_engine(similarity_top_k=3),
        name="normas",
        description="Normas de la tienda: plazos de devolución, envíos y garantía.",
    )
    catalogo = QueryEngineTool.from_defaults(
        indice_productos.as_query_engine(similarity_top_k=3),
        name="catalogo",
        description=(
            "Catálogo: categoría y precio actual de cada producto. "
            "Busca solo por el nombre del producto."
        ),
    )
    return [normas, catalogo, consultar_pedido]
