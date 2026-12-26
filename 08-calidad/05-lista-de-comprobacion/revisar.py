import re
from pathlib import Path

from llama_index.core import Document, Settings, SimpleDirectoryReader, VectorStoreIndex
from llama_index.core.evaluation import RetrieverEvaluator
from llama_index.core.vector_stores import ExactMatchFilter, MetadataFilters
from openinference.instrumentation.llama_index import LlamaIndexInstrumentor

from casos import CASOS
from modelos import configurar_embeddings
from revision_config import TOP_K, TRAZAS_ACTIVAS

AQUI = Path(__file__).resolve().parent
DATOS = AQUI.parents[1] / "datos"

configurar_embeddings()
instrumentador = LlamaIndexInstrumentor()
if TRAZAS_ACTIVAS and not instrumentador.is_instrumented_by_opentelemetry:
    instrumentador.instrument()

documentos = SimpleDirectoryReader(str(DATOS / "politicas")).load_data()
indice = VectorStoreIndex.from_documents(documentos)
nodos = list(indice.docstore.docs.values())
textos = [re.sub(r"\s+", " ", documento.text).strip() for documento in documentos]
sin_repetir = len(set(textos)) == len(textos)

casos_medibles = [(p, d) for p, d in CASOS if d]
recuperador = indice.as_retriever(similarity_top_k=TOP_K)
evaluador = RetrieverEvaluator.from_metric_names(
    ["hit_rate"], retriever=recuperador
)
aciertos = 0
for pregunta, fichero in casos_medibles:
    esperados = {
        nodo.id_
        for nodo in nodos
        if nodo.metadata.get("file_name") == fichero
    }
    resultado = evaluador.evaluate(
        query=pregunta,
        expected_ids=sorted(esperados),
    )
    aciertos += bool(esperados & set(resultado.retrieved_ids))

tenants = [
    Document(
        text="Pedido: chaqueta impermeable, talla M.",
        metadata={"cliente_id": "cliente-ana"},
    ),
    Document(
        text="Pedido: botas de montaña, talla 43.",
        metadata={"cliente_id": "cliente-luis"},
    ),
]
indice_tenants = VectorStoreIndex.from_documents(tenants)
filtros = MetadataFilters(
    filters=[ExactMatchFilter(key="cliente_id", value="cliente-ana")]
)
fuentes = indice_tenants.as_retriever(
    similarity_top_k=2,
    filters=filtros,
).retrieve("¿Qué talla tiene el pedido?")
filtro_ok = bool(fuentes) and all(
    fuente.node.metadata["cliente_id"] == "cliente-ana"
    for fuente in fuentes
)

modelo_ok = bool(Settings.llm and Settings.embed_model)
limite = getattr(Settings.llm, "max_output_tokens", None)
limite_ok = limite is not None
nombre_embeddings = getattr(
    Settings.embed_model, "model_name", type(Settings.embed_model).__name__
)
trazas_ok = LlamaIndexInstrumentor().is_instrumented_by_opentelemetry
revisiones = [
    ("Documentos no vacíos", all(d.text.strip() for d in documentos),
     f"{len(documentos)} ficheros"),
    ("Documentos sin repetir", sin_repetir, f"{len(set(textos))}/{len(textos)} textos"),
    ("Mínimo de preguntas", len(CASOS) >= 8, f"{len(CASOS)} casos"),
    ("Filtro por cliente", filtro_ok,
     f"{len(fuentes)} fuente(s), solo cliente-ana"),
    ("Modelo y embeddings configurados", modelo_ok,
     f"{Settings.llm.model}, {nombre_embeddings}"),
    ("Límite de salida definido", limite_ok, f"máximo {limite} tokens"),
    ("Recuperación medida", aciertos == len(casos_medibles),
     f"{aciertos}/{len(casos_medibles)} documentos esperados, top_k={TOP_K}"),
    ("Instrumentación de LlamaIndex", trazas_ok, f"activa: {trazas_ok}"),
]

for nombre, estado, evidencia in revisiones:
    marca = "ok" if estado else "rojo"
    print(f"[{marca}] {nombre:<34} {evidencia}")

print("\nComprobaciones que requieren una persona:")
print("[a mano] Revisar el tamaño de los nodos y el coste con resultados medidos.")
print("[a mano] Autorizar clientes, retención, acceso a trazas y condiciones del proveedor.")
