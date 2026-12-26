from pathlib import Path

from rich.console import Console
from rich.table import Table
from llama_index.core import SimpleDirectoryReader, VectorStoreIndex
from llama_index.core.node_parser import SentenceSplitter

from modelos import configurar_embeddings

AQUI = Path(__file__).resolve().parent
DATOS = AQUI.parents[1] / "datos"

configurar_embeddings()
preguntas = [
    "¿Cuánto cuesta devolver unas botas por un motivo distinto a cambiar la talla?",
    "¿Hasta qué día puedo devolver un pedido comprado el 20 de diciembre?",
    "¿Cuántos años dura la garantía?",
    "¿Tenéis tienda física en Madrid? Si las políticas no lo indican, "
    "dilo claramente y no inventes la ubicación.",
    "¿Cuánto tarda en llegar el reembolso?",
]
pistas = ["4,95 €", "31 de enero", "3 años", "Madrid", "14 días"]
documentos = SimpleDirectoryReader(
    DATOS / "politicas",
    file_metadata=lambda ruta: {"file_name": Path(ruta).name},
).load_data()
tabla = Table("Tokens", "P", "Fuente", "Pista en nodo", "Fragmento")
for tamano in (128, 512, 1024):
    nodos = SentenceSplitter(chunk_size=tamano, chunk_overlap=0).get_nodes_from_documents(
        documentos, show_progress=False
    )
    recuperador = VectorStoreIndex(nodes=nodos).as_retriever(similarity_top_k=1)
    for numero, (pregunta, pista) in enumerate(zip(preguntas, pistas), start=1):
        resultado = recuperador.retrieve(pregunta)[0]
        nodo = resultado.node
        fuente = nodo.metadata["file_name"]
        evidencia = "sí" if pista.casefold() in nodo.text.casefold() else "no"
        fragmento = " ".join(nodo.text.split())[:30]
        tabla.add_row(str(tamano), str(numero), fuente, evidencia, fragmento)
Console(width=122).print(tabla)
