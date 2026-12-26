from pathlib import Path
from llama_index.core import SimpleDirectoryReader, VectorStoreIndex

from modelos import configurar_embeddings

AQUI = Path(__file__).resolve().parent
DATOS = AQUI.parents[1] / "datos"

configurar_embeddings()
preguntas = Path("preguntas.txt").read_text(encoding="utf-8").splitlines()
actuales = SimpleDirectoryReader(
    DATOS / "politicas", file_metadata=lambda ruta: {"file_name": Path(ruta).name}
).load_data()
antigua = SimpleDirectoryReader(
    AQUI / "datos" / "historico", file_metadata=lambda ruta: {"file_name": Path(ruta).name}
).load_data()
for etiqueta, documentos in (("archivada", antigua), ("vigente", actuales)):
    indice = VectorStoreIndex.from_documents(documentos)
    respuesta = indice.as_query_engine(similarity_top_k=1).query(preguntas[2])
    fuente = respuesta.source_nodes[0]
    print(f"{etiqueta}: {fuente.node.metadata['file_name']}")
    print(str(respuesta).replace("\n", " "))
