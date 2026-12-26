# Chuleta de datos estructurados

| Tarea | Sintaxis | Resultado |
|---|---|---|
| Declarar una forma | `class Envios(BaseModel): destinos: list[Destino]` | El modelo de Pydantic |
| Describir un campo | `precio_euros: float = Field(description="Precio en euros")` | Lo que lee el modelo de cada campo |
| Valores permitidos | `categoria: Literal["Calzado", "Ropa", "Mochilas"]` | El modelo elige uno de la lista |
| Campo que puede faltar | `peso_g: float \| None = Field(description="None si no consta")` | `None` en vez de un número inventado |
| Una regla de rango | `precio_euros: float = Field(gt=0)` | La forma solo admite positivos |
| Pedir la forma al modelo | `modelo_lenguaje.as_structured_llm(Envios).complete(texto)` | Un objeto con `.raw` |
| La respuesta en texto | `respuesta.text` | El JSON que devolvió el modelo |
| El objeto ya validado | `respuesta.raw.destinos` | Los objetos de Python |
| Pedirlo en la instrucción | `json.loads(modelo.complete("Devuelve en JSON ..."))` | Sin garantía de forma: hay que reintentar |
| Ver el esquema que viaja | `OpenAI().responses.parse(model=..., input=..., text_format=Envios).text.format.schema_` | El esquema que recibe el modelo |
| El objeto parseado | `respuesta.output_parsed` de `responses.parse` | Sin pasar por LlamaIndex |
| Cambiar un campo de un objeto ya hecho | `fila.model_copy(update={"precio_euros": 4.95})` | Una copia con el valor nuevo |
| Vaciar un objeto a diccionario | `ficha.model_dump()` | Para escribirlo en un CSV |
| Leer un PDF como filas | `pdfplumber.open(ruta).pages[0].extract_table()` | Una lista de listas |
| Celdas vacías de una tabla | `[celda or "0" for celda in fila]` | Antes de convertir a número |
| Una tabla como texto | `"| " + " | ".join(fila) + " |"` con su línea de separadores | Markdown que sí se puede trocear |
| Trocear por secciones | `MarkdownNodeParser()` | Cada apartado en su nodo |
| Trocear por frases | `SentenceSplitter(chunk_size=100, chunk_overlap=0)` | Corta la tabla por la mitad |
| Ver las líneas de un nodo | `sum("|" in linea for linea in nodo.text.split("\n"))` | Cuántas filas conserva |
| Enviar una imagen | `ImageBlock(path="grafico.png")` en los `blocks` de un `ChatMessage` | El modelo ve el gráfico |
| Leer un gráfico | `modelo.as_structured_llm(Grafico).chat([mensaje]).raw` | Los datos del gráfico, no su descripción |
| Leer un documento complejo | `SimpleDirectoryReader(input_files=["x.pdf"]).load_data()` | Un documento por fichero |
| Abrir SQLite en solo lectura | `create_engine("sqlite:///file:datos.db?mode=ro&uri=true")` | Ningún `INSERT` ni `DELETE` pasa |
| Limitar las tablas | `SQLDatabase(motor, include_tables=["ventas"])` | Solo esas tablas en el esquema |
| Preguntar a la base | `NLSQLTableQueryEngine(sql_database=base, tables=["ventas"])` y `motor.query(pregunta)` | La consulta y el resultado |
| La consulta que se hizo | `respuesta.metadata["sql_query"]` | Para revisarla antes de fiarte |
| El resultado en filas | `respuesta.metadata["result"]` de `synthesize_response=False` | Para compararlo con lo esperado |
| Describir la tabla al motor | `context_query_kwargs={"ventas": DESCRIPCION}` | Explica lo que el esquema no dice |
| Dar ejemplos de consulta | `text_to_sql_prompt=EJEMPLOS` con `PromptTemplate` | El patrón que sigue el modelo |
| Medir cuántas filas ocupa un pedido | `COUNT(DISTINCT pedido_id)` | Un pedido con tres productos ocupa tres filas |

Una forma valida el tipo, no el dato: un precio inventado cumple `float` y `gt=0`. Compara siempre
lo que devolvió el modelo con el documento, campo a campo, y manda a revisión lo que no cuadre.
