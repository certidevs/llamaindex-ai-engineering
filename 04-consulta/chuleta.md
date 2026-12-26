# Chuleta de consulta y respuesta

| Tarea | Sintaxis | Resultado |
|---|---|---|
| Buscar fragmentos | `indice.as_retriever(similarity_top_k=4).retrieve(pregunta)` | Nodos con su similitud |
| Filtrar por metadato | `indice.as_retriever(filters=MetadataFilters(filters=[MetadataFilter(key="categoria", value="envios")]))` | Solo esa categoría |
| Combinar filtros | `MetadataFilters(filters=[...], condition=FilterCondition.OR)` | Varias condiciones |
| Palabras clave | `BM25Retriever.from_defaults(nodes=nodos, similarity_top_k=4)` | Búsqueda léxica |
| Fusionar resultados | `QueryFusionRetriever([vectorial, bm25], similarity_top_k=4)` | Una lista con las dos búsquedas |
| Responder | `indice.as_query_engine(similarity_top_k=3).query(pregunta)` | Respuesta con `source_nodes` |
| Cambiar el prompt | `get_response_synthesizer(text_qa_template=PromptTemplate("..."))` | La plantilla de síntesis |
| Modos de síntesis | `get_response_synthesizer(response_mode="compact")` | Cómo se junta el contexto |
| Preguntar con historial | `indice.as_chat_engine(chat_mode="context")` | Motor de chat |
| Modos de chat | `chat_mode="condense_question"`, `"context"`, `"condense_plus_context"` | Cómo se usa la memoria |
| Memoria con límite | `Memory.from_defaults(token_limit=3000, session_id="cliente-1")` | Corta cuando crece |
| Memoria en disco | `Memory.from_defaults(chat_store=SQLAlchemyChatStore(...))` | Sobrevive al proceso |
| Cortar por similitud | `SimilarityPostprocessor(similarity_cutoff=0.5)` | Fuera los fragmentos bajos |
| Reordenar por otra medida | `SentenceTransformerRerank(model="...", top_n=3)` | Reordena con otro modelo |
| Aplicar un posprocesador a mano | `posprocesador.postprocess_nodes(nodos)` | La lista filtrada |
| Ver el contexto recibido | `modelo.ultimo_prompt` con un modelo de prueba | Lo que se manda de verdad |
| Comprobar una cita | `frase in fuente.node.text` | Si el fragmento la contiene |

Antes de cambiar el prompt, mira qué recibe el modelo: casi siempre el problema está en los
fragmentos que se llevan, no en las palabras de la instrucción.
