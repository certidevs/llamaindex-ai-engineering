import csv
import sys
from pathlib import Path

import httpx
from llama_index.core import SimpleDirectoryReader
from llama_index.llms.openai import OpenAIResponses

import modelos
from ficha import Ficha, FichaSimple

AQUI = Path(__file__).resolve().parent
usos = []


def anotar(respuesta):
    respuesta.read()
    usos.append(respuesta.json()["usage"])


llm = OpenAIResponses(model="gpt-6-luna",
                      http_client=httpx.Client(event_hooks={"response": [anotar]}))
simple = "simple" in sys.argv
clase = FichaSimple if simple else Ficha
salida = "tabla_simple.csv" if simple else "tabla.csv"
estructurado = llm.as_structured_llm(clase)

filas = []
for documento in SimpleDirectoryReader(str(AQUI / "fichas")).load_data():
    ficha = estructurado.complete(documento.text).raw
    fila = {"fichero": documento.metadata["file_name"], **ficha.model_dump()}
    fila["tallas"] = " ".join(fila["tallas"])
    filas.append(fila)

with (AQUI / salida).open("w", newline="", encoding="utf-8") as f:
    tabla = csv.DictWriter(f, fieldnames=list(filas[0]))
    tabla.writeheader()
    tabla.writerows(filas)

for f in filas:
    print(f"{f['fichero']:7}{f['nombre'][:22]:23}{f['categoria'][:24]:25}"
          f"{f['peso_g'] or '':>7}{f['garantia_meses'] or '':>4}")

entrada = sum(u["input_tokens"] for u in usos)
generados = sum(u["output_tokens"] for u in usos)
dolares = (entrada * 0.10 + generados * 0.50) / 1_000_000
print(f"\n{len(filas)} fichas: {entrada} tokens de entrada y {generados} de salida")
print(f"Por ficha: {dolares / len(filas):.6f} $. "
      f"10.000 fichas: {dolares / len(filas) * 10_000:.2f} $")
