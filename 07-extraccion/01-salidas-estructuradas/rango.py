from pydantic import BaseModel, Field

from destinos import Destino, politica
from modelos import modelo_lenguaje


class ConRango(Destino):
    urgente_euros: float = Field(gt=0, description="Precio del envío urgente en euros")


class Envios(BaseModel):
    destinos: list[ConRango]


if __name__ == "__main__":
    for intento in range(1, 4):
        filas = modelo_lenguaje.as_structured_llm(Envios).complete(politica).raw.destinos
        print(intento, [(d.zona[:8], d.urgente_euros) for d in filas])
