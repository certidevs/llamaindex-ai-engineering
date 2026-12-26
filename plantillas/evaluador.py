"""Un evaluador de consultas con su informe, para llevarse a un proyecto propio.

Un RAG no mejora cuando se cree. Este evaluador coge un conjunto de preguntas con lo que cada
respuesta debería cumplir, las pasa por tu sistema y escribe un informe con los aciertos, las
fallidas y el motivo de cada fallo. No llama a ningún modelo: recibe dos funciones.

Uso:

    def responder(pregunta):          # tu sistema, con su índice y su modelo
        respuesta = motor.query(pregunta)
        return Respuesta(
            texto=str(respuesta),
            fuentes=[f.node.metadata["file_name"] for f in respuesta.source_nodes],
        )

    informe = evaluar(CASOS, responder)
    escribir(informe, "informe.md")

Las pruebas de `tests/test_evaluador.py` usan respuestas escritas a mano.
"""

from __future__ import annotations

import json
from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Callable

@dataclass
class Caso:
    """Una pregunta de prueba y lo que su respuesta tiene que cumplir."""

    pregunta: str
    frases: list[str] = field(default_factory=list)
    fuente: str | None = None
    debe_negarse: bool = False


@dataclass
class Respuesta:
    """Lo que contesta el sistema: el texto y los ficheros de donde ha salido."""

    texto: str
    fuentes: list[str] = field(default_factory=list)


@dataclass
class Resultado:
    """El resultado de pasar un caso por el sistema."""

    pregunta: str
    correcto: bool
    motivos: list[str] = field(default_factory=list)
    fuentes: list[str] = field(default_factory=list)


@dataclass
class Informe:
    """El resumen de una pasada entera, listo para escribir a disco."""

    casos: list[Resultado]
    generado: str = field(
        default_factory=lambda: datetime.now(timezone.utc).isoformat(timespec="seconds")
    )

    @property
    def total(self) -> int:
        return len(self.casos)

    @property
    def aciertos(self) -> int:
        return sum(1 for caso in self.casos if caso.correcto)

    @property
    def tasa(self) -> float:
        return self.aciertos / self.total if self.total else 0.0

    def fallidas(self) -> list[Resultado]:
        return [caso for caso in self.casos if not caso.correcto]


def revisar(caso: Caso, respuesta: Respuesta) -> Resultado:
    """Dice si una respuesta cumple lo que pedía su caso, y por qué no si no lo cumple."""
    motivos: list[str] = []
    texto = respuesta.texto.strip()
    if not texto:
        motivos.append("respuesta vacía")
    for frase in caso.frases:
        if frase.lower() not in texto.lower():
            motivos.append(f"falta la frase {frase!r}")
    if caso.fuente and caso.fuente not in respuesta.fuentes:
        motivos.append(f"falta la fuente {caso.fuente!r}")
    if caso.debe_negarse and texto:
        negaciones = ("no consta", "no lo sé", "no tengo", "no dispongo")
        if not any(negacion in texto.lower() for negacion in negaciones):
            motivos.append("debería decir que no lo sabe")
    return Resultado(
        pregunta=caso.pregunta,
        correcto=not motivos,
        motivos=motivos,
        fuentes=list(respuesta.fuentes),
    )


def evaluar(casos: list[Caso], responder: Callable[[str], Respuesta]) -> Informe:
    """Pasa cada caso por el sistema y devuelve el informe de la pasada."""
    if not casos:
        raise ValueError("No hay casos que evaluar")
    resultados = []
    for caso in casos:
        try:
            respuesta = responder(caso.pregunta)
        except Exception as error:  # un caso que revienta también es un fallo que hay que ver
            respuesta = Respuesta(texto="", fuentes=[])
            casos_fallidos = revisar(caso, respuesta)
            casos_fallidos.motivos.append(f"el sistema ha fallado: {error}")
            resultados.append(casos_fallidos)
            continue
        resultados.append(revisar(caso, respuesta))
    return Informe(casos=resultados)


def a_markdown(informe: Informe) -> str:
    """Convierte el informe en markdown, para leerlo o pegarlo en una revisión."""
    lineas = [
        "# Informe de evaluación",
        "",
        f"Generado: {informe.generado}",
        f"Aciertos: {informe.aciertos} de {informe.total} ({informe.tasa:.0%})",
        "",
    ]
    if informe.fallidas():
        lineas += ["## Fallidas", ""]
        for caso in informe.fallidas():
            lineas.append(f"- {caso.pregunta}")
            for motivo in caso.motivos:
                lineas.append(f"  - {motivo}")
            lineas.append(f"  - fuentes: {', '.join(caso.fuentes) or 'ninguna'}")
        lineas.append("")
    lineas += ["## Todas", ""]
    for caso in informe.casos:
        marca = "OK" if caso.correcto else "FALLO"
        lineas.append(f"- [{marca}] {caso.pregunta}")
    return "\n".join(lineas) + "\n"


def a_json(informe: Informe) -> str:
    """Devuelve el informe en JSON, para guardarlo o pasarlo a otra herramienta."""
    return json.dumps(
        {
            "generado": informe.generado,
            "total": informe.total,
            "aciertos": informe.aciertos,
            "tasa": round(informe.tasa, 4),
            "casos": [asdict(caso) for caso in informe.casos],
        },
        ensure_ascii=False,
        indent=2,
    )


def escribir(informe: Informe, ruta: str | Path) -> Path:
    """Guarda el informe en markdown y devuelve la ruta escrita."""
    destino = Path(ruta)
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_text(a_markdown(informe), encoding="utf-8")
    return destino