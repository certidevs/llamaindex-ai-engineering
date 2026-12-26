from llama_index.core import VectorStoreIndex
from llama_index.core.node_parser import SentenceSplitter
from llama_index.core.vector_stores import MetadataFilter, MetadataFilters

from modelos import configurar_embeddings
from versiones import cargar_documentos

preguntas = [
    "¿Cuánto cuesta devolver unas botas por un motivo distinto a cambiar la talla?",
    "¿Hasta qué día puedo devolver un pedido comprado el 20 de diciembre?",
    "¿Cuántos años dura la garantía?",
    "¿Tenéis tienda física en Madrid? Si las políticas no lo indican, "
    "dilo claramente y no inventes la ubicación.",
    "¿Cuánto tarda en llegar el reembolso?",
]
print("Preparando embeddings locales y documentos...")
configurar_embeddings()
documentos = cargar_documentos()
nodos = SentenceSplitter(chunk_size=128, chunk_overlap=20).get_nodes_from_documents(
    documentos, show_progress=False
)
print("Nodos indexados:", len(nodos))
indice = VectorStoreIndex(nodes=nodos)
sin_filtro = indice.as_retriever(similarity_top_k=1)
solo_vigente = indice.as_retriever(
    similarity_top_k=1,
    filters=MetadataFilters(
        filters=[MetadataFilter(key="vigente", value="sí")]
    ),
)
for numero, pregunta in enumerate(preguntas, start=1):
    anterior = sin_filtro.retrieve(pregunta)[0].node
    actual = solo_vigente.retrieve(pregunta)[0].node
    if numero == 1:
        for etiqueta, nodo in (("sin filtro", anterior), ("vigente", actual)):
            print(
                f"Nodo {etiqueta}: {nodo.metadata['file_name']} "
                f"({nodo.metadata['vigente']}) | texto={nodo.text[:26]!r}"
            )
    print(
        f"{numero}. sin filtro: {anterior.metadata['file_name']} "
        f"({anterior.metadata['vigente']}) | vigente: "
        f"{actual.metadata['file_name']} ({actual.metadata['vigente']})",
        flush=True,
    )
    print()
