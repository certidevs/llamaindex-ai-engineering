from pathlib import Path
from llama_index.core import Document

AQUI = Path(__file__).resolve().parent
DATOS = AQUI.parents[1] / "datos"

def cargar_politicas():
    return [Document(text=p.read_text(encoding="utf-8"), metadata={"file_name": p.name})
            for p in sorted(Path(DATOS / "politicas").glob("*.md"))]

if __name__ == "__main__":
    documentos = cargar_politicas()
    print(len(documentos), [d.metadata["file_name"] for d in documentos])
