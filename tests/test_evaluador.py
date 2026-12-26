"""El evaluador: revisa cada caso, cuenta los aciertos y escribe el informe."""

import pytest

from conftest import ruta_plantilla

evaluador = ruta_plantilla("evaluador")

CASOS = [
    evaluador.Caso("¿Cuánto cuesta devolver unas botas?", frases=["4,95"], fuente="devoluciones.md"),
    evaluador.Caso("¿Cuánto tarda un envío normal?", frases=["días"], fuente="envios.md"),
    evaluador.Caso("¿Tenéis tienda en Madrid?", debe_negarse=True),
]


def responder_bien(pregunta):
    return evaluador.Respuesta(
        texto={
            "¿Cuánto cuesta devolver unas botas?": "La recogida cuesta 4,95 €.",
            "¿Cuánto tarda un envío normal?": "Entre dos y cuatro días.",
            "¿Tenéis tienda en Madrid?": "No consta en las políticas.",
        }[pregunta],
        fuentes={
            "¿Cuánto cuesta devolver unas botas?": ["devoluciones.md"],
            "¿Cuánto tarda un envío normal?": ["envios.md"],
            "¿Tenéis tienda en Madrid?": ["calzado.md"],
        }[pregunta],
    )


def test_un_sistema_bueno_aprueba_todo():
    informe = evaluador.evaluar(CASOS, responder_bien)
    assert informe.total == 3
    assert informe.aciertos == 3
    assert informe.tasa == 1.0
    assert informe.fallidas() == []


def test_una_respuesta_sin_la_cifra_falla():
    def responder(pregunta):
        if pregunta == CASOS[0].pregunta:
            return evaluador.Respuesta(texto="Depende del motivo.", fuentes=["devoluciones.md"])
        return responder_bien(pregunta)

    informe = evaluador.evaluar(CASOS, responder)
    assert informe.aciertos == 2
    fallida = informe.fallidas()[0]
    assert fallida.pregunta == CASOS[0].pregunta
    assert any("4,95" in motivo for motivo in fallida.motivos)


def test_una_fuente_que_no_estaba_no_cuela():
    def responder(pregunta):
        if pregunta == CASOS[1].pregunta:
            return evaluador.Respuesta(texto="Entre dos y cuatro días.", fuentes=["calzado.md"])
        return responder_bien(pregunta)

    informe = evaluador.evaluar(CASOS, responder)
    assert informe.aciertos == 2
    assert any("envios.md" in motivo for motivo in informe.fallidas()[0].motivos)


def test_una_pregunta_sin_respuesta_deberia_negarse():
    def responder(pregunta):
        if pregunta == CASOS[2].pregunta:
            return evaluador.Respuesta(texto="Sí, en la calle Mayor.", fuentes=[])
        return responder_bien(pregunta)

    informe = evaluador.evaluar(CASOS, responder)
    assert informe.aciertos == 2
    assert "debería decir que no lo sabe" in informe.fallidas()[0].motivos


def test_un_caso_que_revienta_es_un_fallo_y_no_corta_la_pasada():
    def responder(pregunta):
        if pregunta == CASOS[0].pregunta:
            raise TimeoutError("el modelo no contesta")
        return responder_bien(pregunta)

    informe = evaluador.evaluar(CASOS, responder)
    assert informe.total == 3
    assert informe.aciertos == 2
    assert any("el sistema ha fallado" in motivo for motivo in informe.fallidas()[0].motivos)


def test_sin_casos_no_hay_informe():
    with pytest.raises(ValueError):
        evaluador.evaluar([], responder_bien)


def test_el_informe_se_puede_leer():
    informe = evaluador.evaluar(CASOS, responder_bien)
    markdown = evaluador.a_markdown(informe)
    assert "Aciertos: 3 de 3" in markdown
    assert "## Todas" in markdown
    assert markdown.count("[OK]") == 3

    import json

    datos = json.loads(evaluador.a_json(informe))
    assert datos["aciertos"] == 3 and datos["total"] == 3
    assert len(datos["casos"]) == 3


def test_escribir_deja_el_informe_en_el_lugar_pedidos(tmp_path):
    informe = evaluador.evaluar(CASOS, responder_bien)
    destino = evaluador.escribir(informe, tmp_path / "informes" / "informe.md")
    assert destino.exists()
    assert "Aciertos: 3 de 3" in destino.read_text(encoding="utf-8")