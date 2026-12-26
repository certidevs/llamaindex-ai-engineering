"""El código de las celdas de los cuadernos: que esté bien escrito.

Los cuadernos de las lecciones llaman a la API y no se ejecutan aquí, así que solo se analiza su
código, celda a celda.
"""

import ast
import json

import pytest

from conftest import RAIZ

CUADERNOS = sorted(RAIZ.glob("[0-9][0-9]-*/[0-9][0-9]-*/*.ipynb"))


def celdas_de_codigo(ruta):
    datos = json.loads(ruta.read_text(encoding="utf-8"))
    return [
        (numero, "".join(celda["source"]))
        for numero, celda in enumerate(datos["cells"], 1)
        if celda["cell_type"] == "code"
    ]


def test_hay_cuadernos():
    assert CUADERNOS, "No se ha encontrado ningún cuaderno"


@pytest.mark.parametrize("ruta", CUADERNOS, ids=lambda r: str(r.relative_to(RAIZ)))
def test_el_cuaderno_es_json_valido(ruta):
    datos = json.loads(ruta.read_text(encoding="utf-8"))
    assert datos["nbformat"] == 4
    assert datos["cells"], f"{ruta.name} no tiene celdas"


@pytest.mark.parametrize(
    "ruta", CUADERNOS, ids=lambda r: str(r.relative_to(RAIZ))
)
def test_las_celdas_de_codigo_no_llevan_salidas(ruta):
    for numero, celda in enumerate(
        json.loads(ruta.read_text(encoding="utf-8"))["cells"], 1
    ):
        if celda["cell_type"] != "code":
            continue
        assert celda.get("outputs") == [], f"{ruta.name} celda {numero} trae salidas"
        assert celda.get("execution_count") is None


CASOS_DE_CELDAS = [
    pytest.param(ruta, numero, id=f"{ruta.parent.name}-{numero}")
    for ruta in CUADERNOS
    for numero, _ in celdas_de_codigo(ruta)
]


@pytest.mark.parametrize(("ruta", "numero"), CASOS_DE_CELDAS)
def test_cada_celda_compila(ruta, numero):
    codigo = dict(celdas_de_codigo(ruta))[numero]
    assert codigo.strip(), f"{ruta.name} celda {numero} está vacía"
    ast.parse(codigo)
