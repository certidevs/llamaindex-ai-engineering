"""Cada práctica tiene un enunciado que falla con un mensaje claro y una solución que pasa."""

from pathlib import Path

import pytest

from conftest import RAIZ, cargar

PRACTICAS = sorted(RAIZ.glob("[0-9][0-9]-*/practicas/practica_*.py"))


def test_cada_modulo_trae_practicas():
    assert PRACTICAS, "No se ha encontrado ninguna práctica"
    for modulo in RAIZ.glob("[0-9][0-9]-*"):
        propias = list((modulo / "practicas").glob("practica_*.py"))
        assert propias, f"Faltan prácticas en {modulo.name}"
        assert 2 <= len(propias) <= 3, (
            f"{modulo.name} tiene {len(propias)} prácticas: deberían ser dos o tres"
        )
        for practica in propias:
            assert (practica.parent / "soluciones" / practica.name).exists(), (
                f"Falta la solución de {practica.name}"
            )


@pytest.mark.parametrize("ruta", PRACTICAS, ids=lambda r: str(r.relative_to(RAIZ)))
def test_el_enunciado_falla_con_un_mensaje_claro(ruta):
    modulo = cargar(ruta)
    with pytest.raises(NotImplementedError, match="Pendiente"):
        modulo.comprobar()


@pytest.mark.parametrize("ruta", PRACTICAS, ids=lambda r: str(r.relative_to(RAIZ)))
def test_cada_solucion_existe(ruta):
    solucion = ruta.parent / "soluciones" / ruta.name
    assert solucion.exists(), f"Falta la solución: {solucion}"


@pytest.mark.parametrize("ruta", PRACTICAS, ids=lambda r: str(r.relative_to(RAIZ)))
def test_la_solucion_pasa(ruta):
    solucion = ruta.parent / "soluciones" / ruta.name
    cargar(solucion).comprobar()


@pytest.mark.parametrize("ruta", PRACTICAS, ids=lambda r: str(r.relative_to(RAIZ)))
def test_el_enunciado_trae_su_enunciado(ruta):
    primera = ruta.read_text(encoding="utf-8").splitlines()[0]
    assert primera.startswith('"""Práctica'), "El fichero debería empezar por su enunciado"
    assert "resuelta" not in primera


@pytest.mark.parametrize("ruta", PRACTICAS, ids=lambda r: str(r.relative_to(RAIZ)))
def test_la_solucion_dice_que_esta_resuelta(ruta):
    solucion = ruta.parent / "soluciones" / ruta.name
    primera = solucion.read_text(encoding="utf-8").splitlines()[0]
    assert "resuelta" in primera