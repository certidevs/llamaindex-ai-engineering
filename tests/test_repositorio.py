"""Los ficheros del repositorio: que compilen, que sus datos estén y que el README no mienta."""

import json
import py_compile
from pathlib import Path

import pytest

from conftest import MODULOS, RAIZ

LECCIONES = sorted(p for p in RAIZ.glob("[0-9][0-9]-*/[0-9][0-9]-*") if p.is_dir())
SCRIPTS = sorted(RAIZ.glob("[0-9][0-9]-*/*/*.py"))
DATOS = RAIZ / "datos"


@pytest.mark.parametrize("ruta", SCRIPTS, ids=lambda r: str(r.relative_to(RAIZ)))
def test_los_scripts_compilan(ruta):
    py_compile.compile(str(ruta), doraise=True, cfile="/tmp/compilado.pyc")


@pytest.mark.parametrize("ruta", LECCIONES, ids=lambda r: str(r.relative_to(RAIZ)))
def test_cada_leccion_trae_su_readme(ruta):
    assert (ruta / "README.md").is_file(), f"Falta el README de {ruta.name}"


@pytest.mark.parametrize("modulo", MODULOS, ids=lambda m: m.name)
def test_el_readme_del_modulo_nombra_sus_lecciones(modulo):
    texto = (modulo / "README.md").read_text(encoding="utf-8")
    for leccion in sorted(p for p in modulo.iterdir() if p.is_dir() and p.name[0].isdigit()):
        assert f"]({leccion.name}/)" in texto, f"{modulo.name} no enlaza {leccion.name}"


@pytest.mark.parametrize("modulo", MODULOS, ids=lambda m: m.name)
def test_cada_modulo_trae_chuleta_y_practicas(modulo):
    assert (modulo / "chuleta.md").is_file(), f"Falta la chuleta de {modulo.name}"
    assert (modulo / "practicas" / "README.md").is_file()


def test_el_readme_raiz_enlaza_todos_los_modulos():
    texto = (RAIZ / "README.md").read_text(encoding="utf-8")
    for modulo in MODULOS:
        assert f"]({modulo.name}/)" in texto, f"El README no enlaza {modulo.name}"


def test_repo_json_tiene_los_datos_publicados():
    datos = json.loads((RAIZ / "REPO.json").read_text(encoding="utf-8"))
    assert datos["name"] == "llamaindex-ai-engineering"
    assert 100 <= len(datos["description"]) <= 160
    assert datos["description"].startswith("Código, datos y prácticas del curso")
    assert 6 <= len(datos["topics"]) <= 10
    assert all(tema == tema.lower() and " " not in tema for tema in datos["topics"])
    assert datos["homepage"].startswith("https://")


def test_los_textos_no_llevan_caracteres_prohibidos():
    prohibidos = {"\u2014": "guion largo", "\u00ab": "comilla", "\u00bb": "comilla", "\u2026": "puntos"}
    for ruta in ficheros_de_texto():
        texto = ruta.read_text(encoding="utf-8")
        for simbolo, nombre in prohibidos.items():
            assert simbolo not in texto, f"{ruta.name} lleva {nombre}"


def ficheros_de_texto():
    """Todos los .md y .py del repositorio, sin el entorno ni los datos descargados."""
    omitidos = (RAIZ / ".venv", RAIZ / "datos")
    for ruta in sorted(list(RAIZ.glob("**/*.md")) + list(RAIZ.glob("**/*.py"))):
        if any(ruta.is_relative_to(omitido) for omitido in omitidos):
            continue
        yield ruta


def test_ningun_fichero_trae_rutas_de_un_ordenador():
    # Se escribe por partes para que esta propia prueba no se pille a sí misma.
    marca = "/Use" + "rs/"
    for ruta in ficheros_de_texto():
        texto = ruta.read_text(encoding="utf-8")
        assert marca not in texto, f"{ruta.relative_to(RAIZ)} lleva una ruta personal"


def test_la_licencia_es_la_mit_de_certidevs():
    texto = (RAIZ / "LICENSE").read_text(encoding="utf-8")
    assert "MIT License" in texto
    assert "CertiDevs" in texto


def test_los_datos_se_descargan_y_no_estan_en_el_repositorio():
    assert (DATOS / "descargar.py").is_file()
    gitignore = (RAIZ / ".gitignore").read_text(encoding="utf-8")
    assert "/datos/*" in gitignore
    assert ".env" in gitignore
    assert (RAIZ / ".env.example").is_file()