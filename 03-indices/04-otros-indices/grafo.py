from llama_index.core import PropertyGraphIndex
from llama_index.core.callbacks import CBEventType
from llama_index.core.graph_stores import EntityNode, Relation, SimplePropertyGraphStore
from instrumentar import llama_debug, modelo_lenguaje

almacen = SimplePropertyGraphStore()
botas = EntityNode(name="Botas Aneto", label="producto", properties={"producto_id": 101})
bastones = EntityNode(
    name="Bastones Veleta", label="producto", properties={"producto_id": 131}
)
almacen.upsert_nodes([botas, bastones])
almacen.upsert_relations([
    Relation(label="se_combina_con", source_id=botas.id, target_id=bastones.id)
])
indice = PropertyGraphIndex.from_existing(
    almacen, llm=modelo_lenguaje, embed_kg_nodes=False
)
tripletes = almacen.get_triplets(entity_names=[botas.id])
for origen, relacion, destino in tripletes:
    print(f"Relación declarada: {origen.name} se combina con {destino.name}")
print("Índice:", type(indice).__name__, "relaciones:", len(tripletes))
print(
    "Llamadas de generación:",
    llama_debug.get_event_time_info(CBEventType.LLM).total_count,
)
