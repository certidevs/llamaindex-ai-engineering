# Chuleta de evaluación y calidad

| Tarea | Sintaxis | Resultado |
|---|---|---|
| El índice que se mide | `VectorStoreIndex.from_documents(documentos)` | Para recuperar y evaluar |
| Identificadores que no cambian | `SentenceSplitter(..., id_func=lambda i, d: f"{d.metadata['file_name']}:{i}")` | Los casos de prueba siguen funcionando |
| Un recuperador | `indice.as_retriever(similarity_top_k=3)` | Los nodos que se evaluarían |
| Qué nodo es cuál | `{n.id_ for n in nodos if n.metadata["file_name"] == fichero}` | Los nodos que habría que traer |
| Qué trajo de verdad | `[r.node.node_id for r in recuperador.retrieve(pregunta)]` | El orden de la búsqueda |
| `hit_rate` a mano | `aciertos += bool(posiciones)` y dividir entre el total | Al menos un documento esperado |
| `mrr` a mano | `1 / posiciones[0]` si lo encontró, 0 si no | Cuán arriba apareció |
| La misma medida hecha | `RetrieverEvaluator.from_metric_names(["hit_rate", "mrr"], retriever=recuperador)` | El evaluador del recuperador |
| Evaluar un caso | `evaluador.evaluate(query=pregunta, expected_ids=ids)` | `resultado.metric_vals_dict` |
| Qué trajo el evaluador | `resultado.retrieved_ids` | Para comparar con lo esperado |
| Un juez de fidelidad | `FaithfulnessEvaluator(llm=juez)` y `await fidelidad.aevaluate_response(response=respuesta)` | Si la respuesta se apoya en las fuentes |
| Un juez más barato | `OpenAIResponses(model=..., reasoning_options={"effort": "low"})` | El que juzga, no el que contesta |
| Comprobar la respuesta | `hecho.casefold() in texto.casefold()` | Una pauta, sin modelo |
| Comprobar que dice que no lo sabe | `any(x in texto for x in ("no consta", "no se indica"))` | Para los casos sin fuente |
| Las fuentes de una respuesta | `respuesta.source_nodes` y `fuente.node.metadata["file_name"]` | De dónde sale |
| Cobertura y precisión | `len(ids & set(encontrados)) / len(ids)` y `/ len(encontrados)` | Dos números que se mueven al revés |
| Casos que cambian | `[i for i, (antes, despues) in enumerate(zip(a, b), 1) if antes != despues]` | Los que hay que revisar a mano |
| Preguntas de borrador | `str(Settings.llm.complete(prompt)).strip().splitlines()` | Para revisarlas, no para copiarlas |
| Seguir una consulta | `register(endpoint="http://127.0.0.1:6060/v1/traces", project_name="...", auto_instrument=True)` | Las trazas salen al servidor local |
| Activar la instrumentación | `LlamaIndexInstrumentor().instrument()` y `is_instrumented_by_opentelemetry` | Los spans de LlamaIndex |
| Nombre propio en la traza | `trazador = trace.get_tracer("brujula")` | Tu paso dentro de la traza |
| Medir una tanda | `time.perf_counter()` por pregunta y `statistics.median` de la tanda | La duración, no la sensación |
| Limpiar antes de indexar | `documento.metadata.pop("telefono", None)` o filtrar claves al crear el `Document` | Lo que no se indexa no se recupera |
| Lo que ve el modelo de un nodo | `nodo.get_content(metadata_mode=MetadataMode.LLM)` | El texto que se envía |
| Borrar un documento | `indice.delete_ref_doc(nombre, delete_from_docstore=True)` | Sale del índice |
| Guardar el cambio en disco | `indice.storage_context.persist(persist_dir="indice")` | Al recargarlo, el documento ya no está |
| Comprobar que ya no está | `list(indice.docstore.docs.values())` y contar los que llevan su `cliente_id` | La prueba de que se fue |
| Sustituir un dato en el texto | `patron_correo.sub("[CORREO]", texto)` con un patrón para el correo y otro para el teléfono | El documento se indexa sin el dato |
| Ejecutar sin conexión | `Ollama(model=...)` y `OllamaEmbedding(model_name=...)` en `Settings` | Nada sale del equipo |
| Verificar repetible | `print(f"[{'ok' if estado else 'rojo'}] {nombre} {evidencia}")` por comprobación | Una lista que se puede ejecutar otra vez |

Una métrica que solo mide una configuración no dice si mejora: cambia una sola cosa, mide con las
mismas preguntas y anota los casos que cambiaron. Lo que no se puede automatizar se deja escrito y
firmado por una persona.
