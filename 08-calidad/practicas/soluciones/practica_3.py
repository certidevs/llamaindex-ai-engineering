"""Práctica 3 (resuelta). La lista de comprobación, escrita en código.

Antes de publicar un asistente hay comprobaciones que no necesitan a nadie: si hay documentos
repetidos, si cada revisión tiene su evidencia, si algo está en rojo. Escribe las funciones que
sacan la lista y su veredicto, y comprueba que dicen lo que deben.

Resuélvela y ejecútala desde la raíz del repositorio:

    uv run python 08-calidad/practicas/practica_3.py

Termina en `comprobar()`, que falla mientras quede alguna función sin resolver.
"""

REVISIONES = [
    {"nombre": "Documentos no vacíos", "estado": True, "evidencia": "4 ficheros"},
    {"nombre": "Documentos sin repetir", "estado": True, "evidencia": "4/4 textos"},
    {"nombre": "Mínimo de preguntas", "estado": True, "evidencia": "10 casos"},
    {"nombre": "Recuperación medida", "estado": False, "evidencia": "7/8 documentos"},
    {"nombre": "Coste por consulta", "estado": False, "evidencia": ""},
]

DOCUMENTOS = [
    "Devoluciones: 30 días naturales.",
    "Envíos: 4,95 euros el envío normal.",
    "Devoluciones: 30 días naturales.",
    "",
]


def duplicados(textos: list[str]) -> list[str]:
    vistos, repetidos = set(), []
    for texto in textos:
        if not texto.strip():
            continue
        if texto in vistos and texto not in repetidos:
            repetidos.append(texto)
        vistos.add(texto)
    return repetidos


def sin_evidencia(revisiones: list[dict]) -> list[str]:
    return [r["nombre"] for r in revisiones if not r["evidencia"].strip()]


def rojas(revisiones: list[dict]) -> list[str]:
    return [r["nombre"] for r in revisiones if not r["estado"]]


def publicable(revisiones: list[dict]) -> bool:
    return not rojas(revisiones) and not sin_evidencia(revisiones)


def marcar(revisiones: list[dict]) -> list[str]:
    lineas = []
    for revision in revisiones:
        if not revision["evidencia"].strip():
            marca = "[a mano]"
        elif revision["estado"]:
            marca = "[ok]"
        else:
            marca = "[rojo]"
        evidencia = revision["evidencia"].strip()
        lineas.append(f"{marca} {revision['nombre']} {evidencia}".rstrip())
    return lineas


def comprobar() -> None:
    assert duplicados(DOCUMENTOS) == ["Devoluciones: 30 días naturales."]
    assert duplicados(["a", "b", "a", "c", "b"]) == ["a", "b"]
    assert duplicados(["solo", "uno"]) == []

    assert sin_evidencia(REVISIONES) == ["Coste por consulta"]
    assert rojas(REVISIONES) == ["Recuperación medida", "Coste por consulta"]
    assert not publicable(REVISIONES), "Con una revisión en rojo no se publica"

    lineas = marcar(REVISIONES)
    assert len(lineas) == len(REVISIONES)
    assert lineas[0] == "[ok] Documentos no vacíos 4 ficheros", lineas[0]
    assert lineas[3].startswith("[rojo] Recuperación medida"), lineas[3]
    assert lineas[4].startswith("[a mano] Coste por consulta"), lineas[4]

    limpio = [
        {"nombre": "Documentos no vacíos", "estado": True, "evidencia": "4 ficheros"},
        {"nombre": "Mínimo de preguntas", "estado": True, "evidencia": "10 casos"},
    ]
    assert publicable(limpio), "Sin rojos y con evidencia se puede publicar"
    print(f"{len(rojas(REVISIONES))} en rojo y {len(marcar(limpio))} listas para publicar.")


if __name__ == "__main__":
    comprobar()
    print("Práctica superada.")
