"""Un cliente de modelo con reintentos y registro, para llevarse a un proyecto propio.

La API de un modelo falla de vez en cuando: una conexión que se cae, un límite de peticiones
alcanzado, un servicio que responde tarde. Este cliente rodea la llamada, reintenta lo que
merece la pena y deja rastro de lo que ha hecho, sin imprimir nada por pantalla.

Uso, con cualquier objeto que tenga un método `complete(prompt)`:

    from llama_index.llms.openai import OpenAIResponses

    from cliente_robusto import ClienteRobusto

    cliente = ClienteRobusto(OpenAIResponses(model="gpt-6-luna"))
    texto = cliente.completar("¿Cuánto cuesta devolver unas botas?")

Las pruebas de `tests/test_cliente_robusto.py` usan un modelo de mentira y no llaman a nadie.
"""

from __future__ import annotations

import logging
import time
from dataclasses import dataclass, field
from typing import Callable, Iterable

REGISTRO = logging.getLogger("cliente_robusto")

# Los errores que merecen un reintento: la petición no llegó o el servicio pidió esperar.
TRANSITORIOS = ("timeout", "timed out", "rate limit", "429", "500", "502", "503", "504")


class ErrorDefinitivo(Exception):
    """La petición no se puede reintentar: falta la clave, el modelo no existe, etc."""


@dataclass
class Resultado:
    """Lo que devuelve una llamada: el texto y el rastro de cómo se consiguió."""

    texto: str
    intentos: int
    reintentos: int = 0
    espera_total: float = 0.0
    avisos: list[str] = field(default_factory=list)


def es_transitorio(error: BaseException) -> bool:
    """Dice si el error parece de los que se arreglan esperando y volviendo a intentarlo."""
    if isinstance(error, ErrorDefinitivo):
        return False
    mensaje = f"{type(error).__name__}: {error}".lower()
    return any(pista in mensaje for pista in TRANSITORIOS)


class ClienteRobusto:
    """Llama a un modelo reintentando los fallos transitorios y registrando lo ocurrido."""

    def __init__(
        self,
        modelo,
        reintentos: int = 3,
        espera_base: float = 0.5,
        dormir: Callable[[float], None] = time.sleep,
        registro: logging.Logger | None = None,
    ) -> None:
        if reintentos < 1:
            raise ValueError("reintentos debería ser 1 o más")
        if espera_base < 0:
            raise ValueError("espera_base no puede ser negativa")
        self.modelo = modelo
        self.reintentos = reintentos
        self.espera_base = espera_base
        self.dormir = dormir
        self.registro = registro or REGISTRO

    def completar(self, prompt: str) -> Resultado:
        """Devuelve la respuesta del modelo, reintentando si el fallo es transitorio."""
        if not prompt or not prompt.strip():
            raise ValueError("El prompt está vacío")
        avisos: list[str] = []
        espera_total = 0.0
        for intento in range(1, self.reintentos + 1):
            try:
                respuesta = self.modelo.complete(prompt)
                texto = getattr(respuesta, "text", respuesta)
                self.registro.info("Llamada completada al intento %d", intento)
                return Resultado(
                    texto=str(texto).strip(),
                    intentos=intento,
                    reintentos=intento - 1,
                    espera_total=espera_total,
                    avisos=avisos,
                )
            except Exception as error:
                if not es_transitorio(error) or intento == self.reintentos:
                    self.registro.error("Llamada caída en el intento %d: %s", intento, error)
                    raise
                espera = self.espera_base * (2 ** (intento - 1))
                espera_total += espera
                avisos.append(f"intento {intento}: {type(error).__name__}")
                self.registro.warning(
                    "Intento %d de %d fallado (%s); se espera %.2f s",
                    intento,
                    self.reintentos,
                    error,
                    espera,
                )
                self.dormir(espera)
        raise AssertionError("Inalcanzable: el bucle siempre termina en un return o en un raise")

    def completas(self, prompts: Iterable[str]) -> list[Resultado]:
        """Resuelve una lista de preguntas de una en una, sin detenerse ante un fallo."""
        resultados: list[Resultado] = []
        for prompt in prompts:
            try:
                resultados.append(self.completar(prompt))
            except Exception as error:
                self.registro.error("Pregunta descartada tras los reintentos: %s", error)
                resultados.append(
                    Resultado(
                        texto="",
                        intentos=self.reintentos,
                        reintentos=self.reintentos - 1,
                        avisos=["descartada"],
                    )
                )
        return resultados