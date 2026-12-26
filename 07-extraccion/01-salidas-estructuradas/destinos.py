from pathlib import Path

from pydantic import BaseModel, Field

AQUI = Path(__file__).resolve().parent
DATOS = AQUI.parents[1] / "datos"

politica = (DATOS / "politicas" / "envios.md").read_text(encoding="utf-8")


class Destino(BaseModel):
    zona: str = Field(description="Destino o grupo de destinos")
    dias_min: int = Field(description="Plazo mínimo en días laborables")
    dias_max: int = Field(description="Plazo máximo en días laborables")
    precio_euros: float = Field(description="Precio del envío normal en euros")


class Envios(BaseModel):
    """Destinos de envío que describe la política."""

    destinos: list[Destino]
