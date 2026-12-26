import csv
from base import indice
from llama_index.core.selectors import PydanticSingleSelector
from llama_index.core.tools import FunctionTool, QueryEngineTool
from pathlib import Path

AQUI = Path(__file__).resolve().parent
DATOS = AQUI.parents[1] / "datos"


def buscar_pedido(numero: int) -> str:
    """Busca un pedido por su número en pedidos.csv y devuelve su estado y total."""
    with open(DATOS / "pedidos.csv", encoding="utf-8") as f:
        for fila in csv.DictReader(f):
            if int(fila["pedido_id"]) == numero:
                return (
                    f"Pedido {numero}: estado {fila['estado']}, "
                    f"total {fila['total']} €, canal {fila['canal']}."
                )
    return f"No existe el pedido {numero}."


preguntas = [
    "¿Cuánto cuesta el envío del pedido 52868?",
    "¿Cuánto cuesta devolver el pedido 52868?",
    "¿Qué estado tiene el pedido 52868?",
]
selector = PydanticSingleSelector.from_defaults()
series = (
    (
        "descripciones breves",
        (
            "Normas de la tienda: devoluciones, envíos, garantía y calzado.",
            "Estado y total de un pedido concreto por su número.",
        ),
    ),
    (
        "descripciones con límites",
        (
            "Normas de la tienda: devoluciones, envíos, garantía y calzado. "
            "Da el coste de un envío o de una devolución.",
            "Estado, cliente, ciudad, canal y total de un pedido concreto "
            "por su número. No da el coste de envío ni las normas de devolución.",
        ),
    ),
)
for etiqueta, descripciones in series:
    print(etiqueta)
    herramientas = [
        QueryEngineTool.from_defaults(
            query_engine=indice.as_query_engine(similarity_top_k=3),
            name="normas",
            description=descripciones[0],
        ),
        FunctionTool.from_defaults(
            fn=buscar_pedido, name="pedidos", description=descripciones[1]
        ),
    ]
    for pregunta in preguntas:
        eleccion = selector.select([h.metadata for h in herramientas], pregunta)
        print(" ", herramientas[eleccion.inds[0]].metadata.name, "|", pregunta)
print("buscar_pedido(52868):", buscar_pedido(52868))
