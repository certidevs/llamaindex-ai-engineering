from pathlib import Path

from llama_index.core import SimpleDirectoryReader, VectorStoreIndex
from llama_index.core.node_parser import SentenceSplitter
from modelos import configurar_embeddings

AQUI = Path(__file__).resolve().parent
DATOS = AQUI.parents[1] / "datos"

configurar_embeddings()
documentos = SimpleDirectoryReader(
    DATOS / "politicas",
    file_metadata=lambda ruta: {"file_name": Path(ruta).name},
).load_data()
nodos = SentenceSplitter(chunk_size=64, chunk_overlap=0).get_nodes_from_documents(
    documentos, show_progress=False
)
pregunta = (
    "¿Cuánto paga el cliente por la recogida cuando recibió un producto "
    "distinto al que pidió?"
)
motor = VectorStoreIndex(nodes=nodos).as_query_engine(similarity_top_k=1)
excepcion = next(n for n in nodos if "la tienda paga todos los envíos" in n.text)
for intento in range(1, 6):
    respuesta = motor.query(pregunta)
    texto = " ".join(str(respuesta).split())
    if intento == 1:
        fuente = respuesta.source_nodes[0].node
        print("Fragmento recuperado:", " ".join(fuente.text.split()))
    print(f"{intento}. {texto}")
print("Excepción en otro nodo:", " ".join(excepcion.text.split()))
