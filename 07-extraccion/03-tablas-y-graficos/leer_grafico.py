import csv
from collections import Counter
from pathlib import Path

from llama_index.core.llms import ChatMessage, ImageBlock, TextBlock
from pydantic import BaseModel

from modelos import modelo_lenguaje

AQUI = Path(__file__).resolve().parent
DATOS = AQUI.parents[1] / "datos"


class Mes(BaseModel):
    mes: str
    web: int
    app: int
    tienda: int


class Grafico(BaseModel):
    titulo: str
    meses: list[Mes]


mensaje = ChatMessage(role="user", blocks=[
    ImageBlock(path=str(AQUI / "pedidos_2025.png")),
    TextBlock(text="Lee este gráfico de barras apiladas: "
                   "los pedidos de cada canal en cada mes."),
])
lector = modelo_lenguaje.as_structured_llm(Grafico)
lecturas = [lector.chat([mensaje]).raw for _ in range(3)]

with (DATOS / "pedidos.csv").open(encoding="utf-8", newline="") as f:
    real = Counter((p["fecha"][5:7], p["canal"]) for p in csv.DictReader(f))
print(lecturas[0].titulo)
for mes, numero, canal in [("ene", "01", "web"), ("jun", "06", "web"),
                           ("jun", "06", "app"), ("nov", "11", "app")]:
    vistas = [getattr(m, canal) for g in lecturas for m in g.meses if m.mes == mes]
    print(f"{mes} {canal}: real {real[numero, canal.capitalize()]}, leído {vistas}")
