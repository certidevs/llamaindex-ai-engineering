from pathlib import Path
from llama_index.core import SimpleDirectoryReader, Settings, VectorStoreIndex
from llama_index.core.callbacks import CallbackManager, LlamaDebugHandler
from llama_index.core.callbacks.schema import EventPayload
from llama_index.core.node_parser import SentenceSplitter
from modelos import configurar_embeddings

AQUI = Path(__file__).resolve().parent
DATOS = AQUI.parents[1] / "datos"

configurar_embeddings()
documento = next(
    d for d in SimpleDirectoryReader(
        DATOS / "politicas", file_metadata=lambda ruta: {"file_name": Path(ruta).name}
    ).load_data()
    if d.metadata["file_name"] == "devoluciones.md"
)
texto = documento.get_content()
posicion = texto.index("En una devolución por cualquier otro motivo")
print("DOCUMENTO:", documento.metadata["file_name"], documento.doc_id)
print(texto[posicion:posicion + 145].replace("\n", " "))

nodos = SentenceSplitter(
    chunk_size=80, chunk_overlap=0
).get_nodes_from_documents([documento])
nodo = next(n for n in nodos if "4,95 €" in n.get_content())
print("NODO:", nodo.node_id, "ref_doc_id:", nodo.ref_doc_id)
print("file_name:", nodo.metadata["file_name"])
print(nodo.get_content().replace("\n", " "))

vector = Settings.embed_model.get_text_embedding(nodo.get_content())
print("VECTOR:", len(vector), "componentes")
print("Muestra:", [round(x, 3) for x in vector[:5]])

rastreo = LlamaDebugHandler(print_trace_on_end=False)
Settings.callback_manager = CallbackManager([rastreo])
indice = VectorStoreIndex(nodos)
recuperador = indice.as_retriever(similarity_top_k=2)
pregunta = "¿Cuánto cuesta devolver por un motivo que no sea cambiar la talla?"
recuperados = recuperador.retrieve(pregunta)
for fuente in recuperados:
    print("RECUPERADO:", f"{fuente.score:.2f}", fuente.node.metadata["file_name"])
    print(fuente.node.get_content().replace("\n", " "))

respuesta = indice.as_query_engine(similarity_top_k=2).query(pregunta)
print("RESPUESTA:", respuesta)
print("TEXTO QUE RECIBE EL MODELO:")
for par in rastreo.get_llm_inputs_outputs():
    for evento in par:
        carga = evento.payload or {}
        prompt = carga.get(EventPayload.PROMPT)
        mensajes = carga.get(EventPayload.MESSAGES)
        if prompt:
            print(prompt)
            break
        if mensajes:
            for mensaje in mensajes:
                print(f"{mensaje.role}: {mensaje.content}")
            break
