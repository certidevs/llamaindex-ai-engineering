import logging
from pathlib import Path

from llama_index.core import SimpleDirectoryReader

AQUI = Path(__file__).resolve().parent

logging.getLogger("pypdf").setLevel(logging.ERROR)

for ruta in sorted((AQUI / "entrada").iterdir()):
    try:
        lector = SimpleDirectoryReader(input_files=[ruta], raise_on_error=True)
        documentos = lector.load_data()
    except Exception as error:
        print(f"{ruta.name:22} {error}")
        continue
    for d in documentos:
        print(f"{ruta.name:22} {type(d).__name__:13} {len(d.text):5} caracteres")
