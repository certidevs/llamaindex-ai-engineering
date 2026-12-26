from pathlib import Path
from llama_index.core import SimpleDirectoryReader, VectorStoreIndex

from modelos import configurar_embeddings

AQUI = Path(__file__).resolve().parent
DATOS = AQUI.parents[1] / "datos"

configurar_embeddings()
preguntas = Path("preguntas.txt").read_text(encoding="utf-8").splitlines()
documentos = SimpleDirectoryReader(
    DATOS / "politicas", file_metadata=lambda ruta: {"file_name": Path(ruta).name}
).load_data()
indice = VectorStoreIndex.from_documents(documentos)
motor = indice.as_query_engine(similarity_top_k=2)
for numero, pregunta in enumerate(preguntas, start=1):
    respuesta = motor.query(pregunta)
    print(f"{numero}. {pregunta}")
    print(str(respuesta).replace("\n", " ")[:150])
    fuentes = [f.node.metadata["file_name"] for f in respuesta.source_nodes]
    print("Fuentes:", fuentes)
