# Chuleta de ingesta

| Tarea | Sintaxis | Resultado |
|---|---|---|
| Leer una carpeta | `SimpleDirectoryReader(carpeta).load_data()` | Un documento por fichero |
| Leer solo unos formatos | `SimpleDirectoryReader(carpeta, required_exts=[".md"])` | Descarta el resto |
| Añadir metadatos al leer | `SimpleDirectoryReader(carpeta, file_metadata=funcion)` | La función recibe la ruta |
| Leer un CSV a mano | `csv.DictReader(fichero)` con `encoding="utf-8-sig"` | Filas como diccionarios |
| Una fila, un documento | `Document(text=..., metadata={...})` | Datos que no son texto, indexables |
| Trocear por secciones | `MarkdownNodeParser()` | Un nodo por encabezado |
| Trocear por frases | `SentenceSplitter(chunk_size=128, chunk_overlap=20)` | Nodos de tamaño fijo |
| Ver el solape | `nodo.text` de dos nodos seguidos | Se repiten las últimas frases |
| Transformación propia | `class MiPaso(TransformComponent)` con `__call__(self, nodes, **kwargs)` | Pasa los nodos y los devuelve |
| Montar la tubería | `IngestionPipeline(transformations=[...], docstore=SimpleDocumentStore())` | La tubería de ingesta |
| No repetir trabajo | `docstore_strategy="duplicates_only"` | La segunda pasada no duplica |
| Ejecutar la tubería | `tuberia.run(documents=documentos)` | Los nodos nuevos |
| Guardar la tubería | `tuberia.persist("cache_ingesta")` | Su almacén en disco |
| Reutilizar la tubería | `tuberia.load("cache_ingesta")` | Conserva lo que ya procesó |
| Filtrar por metadato | `MetadataFilters(filters=[MetadataFilter(key="categoria", value="envios")])` | Solo esa categoría |
| El texto para el vector | `nodo.get_content(metadata_mode=MetadataMode.EMBED)` | Sin metadatos de más |
| El texto para redactar | `nodo.get_content(metadata_mode=MetadataMode.LLM)` | Con su procedencia |
| Medir tokens | `TokenCountingHandler()` con `CallbackManager([...])` | Cuánto cuesta el texto |

Regla práctica: los metadatos se ponen al leer o en la tubería, nunca después a mano, porque el
índice guarda una copia de lo que había en el nodo en el momento de indexar.
