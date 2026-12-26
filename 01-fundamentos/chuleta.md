# Chuleta de fundamentos

| Tarea | Sintaxis | Resultado |
|---|---|---|
| Leer una carpeta de documentos | `SimpleDirectoryReader("datos/politicas").load_data()` | Un `Document` por fichero |
| Poner el nombre del fichero | `SimpleDirectoryReader(carpeta, file_metadata=lambda ruta: {"file_name": Path(ruta).name})` | Cada documento lleva su procedencia |
| Un documento a mano | `Document(text=texto, metadata={"file_name": "x.md"})` | Texto con sus metadatos |
| Trocear | `SentenceSplitter(chunk_size=160, chunk_overlap=0)` | Divisor de nodos |
| Trocear sin barra de progreso | `divisor.get_nodes_from_documents(documentos, show_progress=False)` | La lista de nodos |
| El texto de un nodo | `nodo.get_content()` | Lo que se busca y se manda al modelo |
| De dónde sale un nodo | `nodo.metadata["file_name"]` | El fichero del que viene |
| Índice en un paso | `VectorStoreIndex.from_documents(documentos)` | Índice con sus embeddings |
| Índice desde nodos ya troceados | `VectorStoreIndex(nodos, show_progress=False)` | Índice sin volver a trocear |
| Buscar fragmentos | `indice.as_retriever(similarity_top_k=2).retrieve(pregunta)` | Nodos con su similitud |
| Responder | `indice.as_query_engine(similarity_top_k=1).query(pregunta)` | La respuesta redactada |
| Abrir la respuesta | `respuesta.source_nodes` | Los nodos que la sustentan |
| Conversar con memoria | `indice.as_chat_engine(chat_mode="context")` | Un motor de chat |
| El modelo de lenguaje | `Settings.llm = OpenAIResponses(model="gpt-6-luna")` | Vale para todo el proceso |
| El modelo de embeddings | `Settings.embed_model = FastEmbedEmbedding(model_name="...")` | Se usa al indexar y al buscar |
| Mirar el índice por dentro | `indice.index_struct.nodes_dict` | Los nodos que hay guardados |
| Cuántos nodos hay | `len(indice.index_struct.nodes_dict)` | El tamaño del índice |

Dos detalles que se olvidan siempre: `chunk_size` se cuenta en tokens, no en caracteres, y una
similitud alta no demuestra que el fragmento responda la pregunta. Lee el texto antes de usarlo.
