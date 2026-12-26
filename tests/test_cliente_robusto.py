"""El cliente con reintentos: reintenta lo transitorio y no reintenta lo demás."""

import logging

import pytest

from conftest import ruta_plantilla

cliente = ruta_plantilla("cliente_robusto")


class ModeloDeMentira:
    """Fallar las primeras veces y acertar al final, o fallar siempre."""

    def __init__(self, fallos=0, error=RuntimeError("429 rate limit exceeded")):
        self.fallos = fallos
        self.error = error
        self.llamadas = 0

    def complete(self, prompt):
        self.llamadas += 1
        if self.llamadas <= self.fallos:
            raise self.error
        return type("Respuesta", (), {"text": f" Respuesta a: {prompt} "})()


def dormir_rapido(segundos):
    """En las pruebas no se espera de verdad."""


def test_contesta_al_primer_intento():
    modelo = ModeloDeMentira()
    resultado = cliente.ClienteRobusto(modelo, dormir=dormir_rapido).completar("hola")
    assert resultado.texto == "Respuesta a: hola"
    assert resultado.intentos == 1 and resultado.reintentos == 0
    assert modelo.llamadas == 1


def test_reintenta_un_fallo_transitorio():
    modelo = ModeloDeMentira(fallos=2)
    esperas = []
    resultado = cliente.ClienteRobusto(
        modelo, reintentos=3, espera_base=0.5, dormir=esperas.append
    ).completar("hola")
    assert resultado.intentos == 3
    assert resultado.reintentos == 2
    assert esperas == [0.5, 1.0], "La espera debería crecer en cada intento"
    assert len(resultado.avisos) == 2


def test_un_error_que_no_se_arregla_esperando_se_pasa():
    modelo = ModeloDeMentira(fallos=9, error=ValueError("la clave no es válida"))
    with pytest.raises(ValueError):
        cliente.ClienteRobusto(modelo, dormir=dormir_rapido).completar("hola")
    assert modelo.llamadas == 1, "Un error definitivo no debería reintentarse"


def test_agota_los_intentos_y_avisa():
    modelo = ModeloDeMentira(fallos=99)
    with pytest.raises(RuntimeError):
        cliente.ClienteRobusto(modelo, reintentos=2, dormir=dormir_rapido).completar("hola")
    assert modelo.llamadas == 2


def test_un_prompt_vacio_no_se_manda():
    modelo = ModeloDeMentira()
    with pytest.raises(ValueError):
        cliente.ClienteRobusto(modelo, dormir=dormir_rapido).completar("   ")
    assert modelo.llamadas == 0


def test_las_preguntas_que_recientan_no_detienen_al_resto(caplog):
    class Alterno:
        def __init__(self):
            self.llamadas = 0

        def complete(self, prompt):
            self.llamadas += 1
            if prompt == "mala":
                raise RuntimeError("503 service unavailable")
            return type("Respuesta", (), {"text": "ok"})()

    resultados = cliente.ClienteRobusto(
        Alterno(), reintentos=1, dormir=dormir_rapido
    ).completas(["buena", "mala", "otra"])
    assert [r.texto for r in resultados] == ["ok", "", "ok"]
    assert resultados[1].avisos == ["descartada"]


def test_el_registro_no_imprime_nada_en_pantalla(caplog):
    registro = logging.getLogger("prueba-cliente")
    with caplog.at_level(logging.WARNING, logger="prueba-cliente"):
        cliente.ClienteRobusto(
            ModeloDeMentira(fallos=1), dormir=dormir_rapido, registro=registro
        ).completar("hola")
    assert "Intento 1 de 3 fallado" in caplog.text