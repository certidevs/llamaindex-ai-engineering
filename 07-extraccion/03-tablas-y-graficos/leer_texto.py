import logging
from pathlib import Path

from llama_index.core import SimpleDirectoryReader

from modelos import modelo_lenguaje

AQUI = Path(__file__).resolve().parent

documento = SimpleDirectoryReader(
    input_files=[str(AQUI / "existencias_ropa.pdf")]
).load_data()[0]
logging.getLogger().setLevel(logging.WARNING)
lineas = documento.text.split("\n")
i = lineas.index("Forro polar Gredos")
print(" / ".join(lineas[2:8]))
print(" / ".join(lineas[i:i + 4]))
pregunta = "¿Cuántas unidades quedan del Forro polar Gredos en talla M? Solo el número."
for _ in range(4):
    print("Modelo:", modelo_lenguaje.complete(f"{documento.text}\n\n{pregunta}").text)
