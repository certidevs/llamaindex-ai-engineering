"""Un esqueleto de aplicación sobre un índice, para llevarse a un proyecto propio.

Reúne en una sola clase lo que de verdad hace falta antes de enseñar un asistente: recibir la
pregunta, comprobarla, recuperar los fragmentos, descartar los que no pasen el corte, preguntar
al modelo y devolver la respuesta con sus fuentes. Lo demás (la web, la cola, los permisos) se
monta encima.

Uso, con un recuperador y un generador ya montados sobre tu índice:

    from servicio_consultas import ServicioConsultas, PeticionInvalida

    servicio = ServicioConsultas(
        recuperador=RecuperadorDeIndice(indice),
        generador=GeneradorDeModelo(modelo),
        cuantos=4,
        corte=0.35,
    )
    try:
        respuesta = servicio.consultar("¿Cuánto cuesta devolver unas botas?")
    except PeticionInvalida as error:
        print(error)
    print(respuesta.texto, respuesta.fuentes)

El servicio no crea el índice ni el modelo: los recibe, así que se puede probar con piezas de
mentira, como hacen las pruebas de `tests/test_servicio.py`.
"""

from __future__ import annotations

import logging
from dataclasses import dataclass, field
from typing import Protocol

REGISTRO = logging.getLogger("servicio_consultas")

LONGITUD_MAXIMA = 500


class PeticionInvalida(Exception):
    """La pregunta no se puede atender: está vacía, es demasiado larga o no es texto."""


class ModeloNoDisponible(Exception):
    """El modelo ha fallado y la aplicación no tiene con qué contestar."""


@dataclass
class Fragmento:
    """Un fragmento recuperado, con su texto y de dónde sale."""

    texto: str
    fuente: str
    similitud: float = 0.0


class Recuperador(Protocol):
    """Lo que el servicio espera de quien trae los fragmentos."""

    def recuperar(self, pregunta: str, cuantos: int) -> list[Fragmento]:
        ...


class Generador(Protocol):
    """Lo que el servicio espera de quien redacta la respuesta."""

    def redactar(self, pregunta: str, fragmentos: list[Fragmento]) -> str:
        ...


@dataclass
class Respuesta:
    """La respuesta que ve quien pregunta."""

    texto: str
    fuentes: list[str] = field(default_factory=list)
    fragmentos: list[Fragmento] = field(default_factory=list)
    sin_contexto: bool = False


def construir_contexto(fragmentos: list[Fragmento]) -> str:
    """Escribe los fragmentos con su procedencia, que es lo que después se puede citar."""
    bloques = []
    for numero, fragmento in enumerate(fragmentos, start=1):
        bloques.append(f"[{numero}] ({fragmento.fuente}) {fragmento.texto.strip()}")
    return "\n\n".join(bloques)


class ServicioConsultas:
    """Recibe una pregunta y devuelve una respuesta con sus fuentes."""

    def __init__(
        self,
        recuperador: Recuperador,
        generador: Generador,
        cuantos: int = 4,
        corte: float = 0.0,
        registro: logging.Logger | None = None,
    ) -> None:
        if cuantos < 1:
            raise ValueError("cuantos debería ser 1 o más")
        if not 0.0 <= corte <= 1.0:
            raise ValueError("corte debería estar entre 0,0 y 1,0")
        self.recuperador = recuperador
        self.generador = generador
        self.cuantos = cuantos
        self.corte = corte
        self.registro = registro or REGISTRO

    def comprobar(self, pregunta: str) -> str:
        """Devuelve la pregunta limpia o explica por qué no se puede atender."""
        if not isinstance(pregunta, str):
            raise PeticionInvalida("La pregunta debería ser texto")
        limpia = " ".join(pregunta.split())
        if not limpia:
            raise PeticionInvalida("La pregunta está vacía")
        if len(limpia) > LONGITUD_MAXIMA:
            raise PeticionInvalida(
                f"La pregunta tiene {len(limpia)} caracteres y el límite es {LONGITUD_MAXIMA}"
            )
        return limpia

    def consultar(self, pregunta: str) -> Respuesta:
        """Atiende una pregunta: recupera, redacta y devuelve la respuesta con sus fuentes."""
        limpia = self.comprobar(pregunta)
        fragmentos = [
            fragmento
            for fragmento in self.recuperador.recuperar(limpia, self.cuantos)
            if fragmento.similitud >= self.corte and fragmento.texto.strip()
        ]
        if not fragmentos:
            self.registro.warning("Sin fragmentos por encima del corte %.2f", self.corte)
            return Respuesta(
                texto="No consta en las políticas que tengo cargadas.",
                fuentes=[],
                fragmentos=[],
                sin_contexto=True,
            )
        try:
            texto = self.generador.redactar(limpia, fragmentos)
        except Exception as error:
            self.registro.error("El modelo no ha podido redactar: %s", error)
            raise ModeloNoDisponible("El modelo no ha contestado") from error
        fuentes = list(dict.fromkeys(fragmento.fuente for fragmento in fragmentos))
        self.registro.info(
            "Respondida con %d fragmentos de %d fuentes", len(fragmentos), len(fuentes)
        )
        return Respuesta(texto=texto.strip(), fuentes=fuentes, fragmentos=fragmentos)