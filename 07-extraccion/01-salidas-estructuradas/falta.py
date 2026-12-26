from pydantic import BaseModel, Field

from destinos import Destino, politica
from modelos import modelo_lenguaje


class Obligado(Destino):
    urgente_euros: float = Field(description="Precio del envío urgente en euros")


class Opcional(Destino):
    urgente_euros: float | None = Field(description="Precio del envío urgente en euros")


for clase in (Obligado, Opcional):

    class Envios(BaseModel):
        destinos: list[clase]

    filas = modelo_lenguaje.as_structured_llm(Envios).complete(politica).raw.destinos
    print(clase.__name__)
    for d in filas:
        print(f"  {d.zona}: {d.urgente_euros}")
