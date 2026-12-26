from typing import Literal

from pydantic import BaseModel, Field

CATEGORIAS = ["Calzado", "Ropa", "Mochilas", "Acampada", "Electrónica", "Accesorios"]


class FichaSimple(BaseModel):
    nombre: str
    categoria: str
    tallas: list[str]
    peso_g: float | None = Field(description="Peso en gramos")
    garantia_meses: int | None = Field(description="Meses de garantía")


class Ficha(BaseModel):
    nombre: str = Field(description="Nombre del producto tal como aparece")
    categoria: Literal["Calzado", "Ropa", "Mochilas", "Acampada", "Electrónica",
                       "Accesorios"]
    tallas: list[str] = Field(
        description="Todas las tallas, una a una (36, 37 o XS, S). Única si solo hay una")
    peso_g: float | None = Field(
        description="Peso en gramos del artículo completo tal como se vende: el par si son "
        "dos piezas, con lo que vaya incluido. None si no consta")
    garantia_meses: int | None = Field(
        description="Meses de garantía que dice la ficha. None si no lo dice")
