import json
from pathlib import Path
from compatibilidad import comprobar_modelo

manifiesto = json.loads(Path("indice/manifiesto.json").read_text())
modelo_configurado = "sentence-transformers/all-MiniLM-L6-v2"
try:
    comprobar_modelo(manifiesto["modelo_embeddings"], modelo_configurado)
except ValueError:
    print("Carga detenida: el modelo de embeddings no coincide")
