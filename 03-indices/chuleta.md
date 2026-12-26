# Chuleta de índices y almacenamiento

| Tarea | Sintaxis | Resultado |
|---|---|---|
| Índice desde documentos | `VectorStoreIndex.from_documents(documentos)` | Atajo que trocea e indexa |
| Índice desde nodos | `VectorStoreIndex(nodos, storage_context=contexto, show_progress=False)` | Índice sobre nodos ya hechos |
| Poner nombre al índice | `indice.set_index_id("politicas")` | Se puede abrir por su nombre |
| Abrir un índice por dentro | `indice.index_struct.nodes_dict` | Los nodos del índice |
| El almacén de documentos | `indice.docstore.docs` | Lo que se ha guardado |
| Contexto de almacenamiento | `StorageContext.from_defaults()` | Agrupa los tres almacenes |
| Guardar en disco | `indice.storage_context.persist(persist_dir="indice")` | Escribe los ficheros del índice |
| Reabrir | `load_index_from_storage(StorageContext.from_defaults(persist_dir="indice"), index_id="politicas")` | El índice de vuelta |
| Dos índices en un sitio | `StorageContext.from_defaults(index_store=SimpleIndexStore(), docstore=SimpleDocumentStore())` | Cada uno con su nombre |
| Ver los nombres guardados | `contexto.index_store.index_structs()` | La lista de estructuras |
| Añadir nodos | `indice.insert_nodes(nodos)` | Sin rehacer el índice |
| Quitar un documento | `indice.delete_ref_doc(doc_id, delete_from_docstore=True)` | Fuera del índice y del almacén |
| Índice de palabras clave | `KeywordTableIndex(nodes=nodos)` | Búsqueda por clave exacta |
| Índice de resumen | `SummaryIndex(nodes=nodos)` | Resume el documento entero |
| Índice en árbol | `TreeIndex(nodes=nodos)` | Resúmenes por niveles |
| Índice de conocimiento | `PropertyGraphIndex(nodes=nodos)` | Entidades y relaciones |
| Comprobar la dimensión | `len(Settings.embed_model.get_text_embedding("prueba"))` | Todos los vectores miden lo mismo |

Un índice guardado con un modelo de embeddings solo se puede recargar con ese mismo modelo: si
cambia, los vectores viejos no se pueden comparar con los nuevos.
