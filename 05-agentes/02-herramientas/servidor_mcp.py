from mcp.server.mcpserver import MCPServer

from pedidos import consultar_pedido

servidor = MCPServer("brujula")


@servidor.tool()
def estado_pedido(pedido_id: str) -> str:
    """Estado, fecha de compra, total y productos de un pedido de la tienda."""
    return consultar_pedido(pedido_id)


if __name__ == "__main__":
    servidor.run(transport="stdio")
