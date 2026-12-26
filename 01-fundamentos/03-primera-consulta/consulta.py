from pathlib import Path
from llama_index.core import SimpleDirectoryReader, VectorStoreIndex

from modelos import configurar_embeddings

AQUI = Path(__file__).resolve().parent
DATOS = AQUI.parents[1] / "datos"

configurar_embeddings()
documentos = SimpleDirectoryReader(
    DATOS / "politicas", file_metadata=lambda ruta: {"file_name": Path(ruta).name}
).load_data()
documento = documentos[0]
print("Primer documento cargado:", documento.metadata["file_name"])
print(documento.get_content()[:160].replace("\n", " "))
indice = VectorStoreIndex.from_documents(documentos)
motor = indice.as_query_engine(similarity_top_k=1)
respuesta = motor.query("¿Cuánto cuesta devolver si no es un cambio de talla?")
print("Respuesta:", respuesta)
for fuente in respuesta.source_nodes:
    print(f"Fuente: {fuente.node.metadata['file_name']} (similitud {fuente.score:.2f})")
    fragmento = next(
        linea.strip()
        for linea in fuente.node.get_content().splitlines()
        if "4,95 €" in linea
    )
    print("Fragmento:", fragmento)
