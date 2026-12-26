"""El esqueleto de aplicación: comprueba la pregunta, corta por similitud y cita sus fuentes."""

import pytest

from conftest import ruta_plantilla

servicio = ruta_plantilla("servicio_consultas")


class RecuperadorDeMentira:
    """Devuelve fragmentos escritos a mano, con su similitud."""

    def __init__(self, fragmentos):
        self.fragmentos = fragmentos
        self.preguntas = []

    def recuperar(self, pregunta, cuantos):
        self.preguntas.append(pregunta)
        return self.fragmentos[:cuantos]


class GeneradorDeMentira:
    """Redacta con lo que le mandan, sin llamar a nadie."""

    def __init__(self, texto="La recogida cuesta 4,95 €.", fallo=None):
        self.texto = texto
        self.fallo = fallo
        self.contextos = []
        self.fragmentos = []

    def redactar(self, pregunta, fragmentos):
        self.fragmentos.append(list(fragmentos))
        self.contextos.append(servicio.construir_contexto(fragmentos))
        if self.fallo:
            raise self.fallo
        return self.texto


FRAGMENTOS = [
    servicio.Fragmento("La recogida cuesta 4,95 €.", "devoluciones.md", 0.62),
    servicio.Fragmento("El envío normal tarda de dos a cuatro días.", "envios.md", 0.31),
]


def test_contesta_con_sus_fuentes():
    recuperador = RecuperadorDeMentira(FRAGMENTOS)
    generador = GeneradorDeMentira()
    respuesta = servicio.ServicioConsultas(recuperador, generador).consultar(
        "¿Cuánto cuesta devolver?"
    )
    assert respuesta.texto == "La recogida cuesta 4,95 €."
    assert respuesta.fuentes == ["devoluciones.md", "envios.md"]
    assert not respuesta.sin_contexto
    assert "devoluciones.md" in generador.contextos[0]


def test_el_corte_deja_fuera_lo_que_no_pasa():
    recuperador = RecuperadorDeMentira(FRAGMENTOS)
    generador = GeneradorDeMentira()
    servicio.ServicioConsultas(recuperador, generador, cuantos=2, corte=0.5).consultar(
        "¿Cuánto cuesta devolver?"
    )
    assert [f.fuente for f in generador.fragmentos[0]] == ["devoluciones.md"]
    assert "envios.md" not in generador.contextos[0]


def test_sin_fragmentos_no_se_inventa_nada():
    recuperador = RecuperadorDeMentira([])
    generador = GeneradorDeMentira()
    respuesta = servicio.ServicioConsultas(recuperador, generador).consultar("¿Y ahora?")
    assert respuesta.sin_contexto
    assert respuesta.fuentes == []
    assert generador.contextos == [], "Sin fragmentos no debería preguntarse al modelo"


def test_una_pregunta_vacia_o_muy_larga_no_se_atiende():
    recuperador = RecuperadorDeMentira(FRAGMENTOS)
    generador = GeneradorDeMentira()
    servicio_local = servicio.ServicioConsultas(recuperador, generador)
    with pytest.raises(servicio.PeticionInvalida):
        servicio_local.consultar("   ")
    with pytest.raises(servicio.PeticionInvalida):
        servicio_local.consultar("x" * (servicio.LONGITUD_MAXIMA + 1))
    with pytest.raises(servicio.PeticionInvalida):
        servicio_local.consultar(None)
    assert recuperador.preguntas == []


def test_los_espacios_de_sobra_desaparecen():
    recuperador = RecuperadorDeMentira(FRAGMENTOS)
    servicio.ServicioConsultas(recuperador, GeneradorDeMentira()).consultar(
        "  ¿Cuánto   cuesta\ndevolver?  "
    )
    assert recuperador.preguntas == ["¿Cuánto cuesta devolver?"]


def test_si_el_modelo_falla_se_avisa_y_no_se_devuelve_un_texto_qualquiera():
    recuperador = RecuperadorDeMentira(FRAGMENTOS)
    generador = GeneradorDeMentira(fallo=RuntimeError("503"))
    with pytest.raises(servicio.ModeloNoDisponible):
        servicio.ServicioConsultas(recuperador, generador).consultar("¿Cuánto cuesta devolver?")


@pytest.mark.parametrize("cuantos", [0, -1])
def test_pedir_cero_fragmentos_no_tiene_sentido(cuantos):
    with pytest.raises(ValueError):
        servicio.ServicioConsultas(
            RecuperadorDeMentira(FRAGMENTOS), GeneradorDeMentira(), cuantos=cuantos
        )


def test_un_corte_fuera_de_rango_no_se_acepta():
    with pytest.raises(ValueError):
        servicio.ServicioConsultas(
            RecuperadorDeMentira(FRAGMENTOS), GeneradorDeMentira(), corte=1.5
        )


def test_el_contexto_numera_las_fuentes():
    contexto = servicio.construir_contexto(FRAGMENTOS)
    assert contexto.splitlines()[0].startswith("[1] (devoluciones.md)")
    assert "[2] (envios.md)" in contexto