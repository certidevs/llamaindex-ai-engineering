import json

from llama_index.core.tools import FunctionTool

from pedidos import consultar_pedido

herramienta = FunctionTool.from_defaults(
    consultar_pedido,
    name="estado_del_pedido",
    description="Estado, fecha, total y productos de un pedido por su número.",
)
esquema = herramienta.metadata.to_openai_tool()["function"]
print(json.dumps(esquema, indent=2, ensure_ascii=False))
