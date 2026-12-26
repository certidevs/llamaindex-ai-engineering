"""Práctica 1 (resuelta). Las métricas de la recuperación, calculadas a mano.

Antes de fiarte del evaluador conviene saber qué mide. Aquí calculas tú el `hit_rate`, el `mrr` y la
precisión a `k` sobre cuatro preguntas y lo que trajo un recuperador de prueba, con los números que
ya sabes que salen.

Resuélvela y ejecútala desde la raíz del repositorio:

    uv run python 08-calidad/practicas/practica_1.py

Termina en `comprobar()`, que falla mientras quede alguna función sin resolver.
"""

from math import isclose

# Cada caso es una pregunta y el documento que debería aparecer en lo recuperado.
CASOS = [
    ("¿Cuánto tarda un envío?", "envios.md"),
    ("¿Cuánto cuesta el envío normal?", "envios.md"),
    ("¿Qué garantía tienen?", "garantia.md"),
    ("¿Y las botas de montaña?", "calzado.md"),
]

# Lo que trajo el recuperador de prueba a cada pregunta, en orden.
TRAIDOS = {
    "¿Cuánto tarda un envío?": ["envios.md", "garantia.md", "calzado.md"],
    "¿Cuánto cuesta el envío normal?": ["garantia.md", "envios.md", "devoluciones.md"],
    "¿Qué garantía tienen?": ["envios.md", "devoluciones.md", "envios.md"],
    "¿Y las botas de montaña?": ["calzado.md", "envios.md", "devoluciones.md"],
}


def posicion(esperado: str, traidos: list[str]) -> int | None:
    for puesto, fichero in enumerate(traidos, 1):
        if fichero == esperado:
            return puesto
    return None


def hit_rate() -> float:
    aciertos = sum(
        posicion(esperado, TRAIDOS[pregunta]) is not None for pregunta, esperado in CASOS
    )
    return aciertos / len(CASOS)


def mrr() -> float:
    puestos = []
    for pregunta, esperado in CASOS:
        puesto = posicion(esperado, TRAIDOS[pregunta])
        puestos.append(1 / puesto if puesto else 0)
    return sum(puestos) / len(puestos)


def precision_at_k(k: int) -> float:
    totales = []
    for pregunta, esperado in CASOS:
        primero = TRAIDOS[pregunta][:k]
        totales.append(len({esperado} & set(primero)) / k)
    return sum(totales) / len(totales)


def comprobar() -> None:
    assert posicion("envios.md", TRAIDOS["¿Cuánto tarda un envío?"]) == 1
    assert posicion("envios.md", TRAIDOS["¿Cuánto cuesta el envío normal?"]) == 2
    assert posicion("garantia.md", TRAIDOS["¿Qué garantía tienen?"]) is None
    assert posicion("calzado.md", ["devoluciones.md"]) is None

    assert isclose(hit_rate(), 0.75), f"hit_rate {hit_rate()}, se esperaba 0.75"
    assert isclose(mrr(), 0.625), f"mrr {mrr()}, se esperaba 0.625"
    assert isclose(precision_at_k(1), 0.5), f"precision@1 {precision_at_k(1)}, 0.5"
    assert isclose(precision_at_k(2), 0.375), f"precision@2 {precision_at_k(2)}, 0.375"
    assert isclose(precision_at_k(3), 0.25), f"precision@3 {precision_at_k(3)}, 0.25"
    assert precision_at_k(3) <= precision_at_k(1), "Ampliar la recuperación no sube la precisión"
    print("hit_rate 0,75  mrr 0,625  precision@1 0,5  precision@3 0,25")


if __name__ == "__main__":
    comprobar()
    print("Práctica superada.")
