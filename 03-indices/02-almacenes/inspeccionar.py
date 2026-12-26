import json
from pathlib import Path

carpeta = Path("almacen")
docstore = json.loads((carpeta / "docstore.json").read_text())
nodo = next(v["__data__"] for v in docstore["docstore/data"].values())
datos = json.loads((carpeta / "default__vector_store.json").read_text())
vector = next(iter(datos["embedding_dict"].values()))
ficheros = sorted(p.name for p in carpeta.glob("*.json"))
print(f"Ficheros: {len(ficheros)}")
for fichero in ficheros:
    print(" -", fichero)
relacion = bool(nodo["relationships"].get("1"))
titulo = nodo["text"].splitlines()[0].removeprefix("# ")
print("Texto:", titulo)
print("Origen:", nodo["metadata"]["file_name"], "| relación:", relacion)
print("Vector:", len(vector), vector[:3])
