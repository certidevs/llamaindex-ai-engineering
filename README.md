# llamaindex-ai-engineering

Código, datos y prácticas del curso **LlamaIndex** de [CertiDevs](https://certidevs.com/itinerarios/ai-engineering/), uno de los repositorios que acompañan a la carrera de AI Engineering.

Aquí está el material de trabajo del curso: los scripts de cada lección, ejecutables de principio a fin con los documentos de Brújula, y prácticas nuevas para repetirlos. **No sustituye al curso**: las explicaciones, las capturas, los diagramas y los retos evaluables están en el campus.

## Cómo empezar

Necesitas [uv](https://docs.astral.sh/uv/) y un editor con soporte para Python y Jupyter. Abre la raíz de este repositorio como carpeta de trabajo, para que los ejemplos encuentren `datos/`:

```bash
# Crea el entorno y baja Python y las bibliotecas
uv sync

# Descarga y descomprime los datos de Brújula en datos/
uv run python datos/descargar.py
```

Copia `.env.example` a `.env` y pega ahí tu clave de OpenAI. Los ficheros de las lecciones importan `modelos.py`, que crea el cliente al importarse y pide la clave, aunque el ejemplo no haga ninguna llamada; las prácticas y las pruebas funcionan sin clave. Los datos no se suben al repositorio: se descargan, porque son los mismos siempre.

## Qué hay dentro

| Módulo | Lecciones | Carpeta |
|---|---:|---|
| 1. Qué es LlamaIndex y primera aplicación | 4 | [`01-fundamentos`](01-fundamentos/) |
| 2. Carga e ingesta | 4 | [`02-ingesta`](02-ingesta/) |
| 3. Índices y almacenamiento | 4 | [`03-indices`](03-indices/) |
| 4. Recuperación y respuesta | 5 | [`04-consulta`](04-consulta/) |
| 5. Agentes con herramientas | 4 | [`05-agentes`](05-agentes/) |
| 6. Flujos de trabajo | 4 | [`06-flujos`](06-flujos/) |
| 7. Datos estructurados | 4 | [`07-extraccion`](07-extraccion/) |
| 8. Evaluación y calidad | 5 | [`08-calidad`](08-calidad/) |

Cada lección es una carpeta `NN-nombre` con su `README.md` y el código de la lección, en el mismo orden en que aparece. Cada `README` dice qué hay y cómo se ejecuta; la explicación del tema está en la lección del curso.

### Módulo 1. Qué es LlamaIndex y primera aplicación

| Lección | Carpeta | Qué lleva |
|---|---|---|
| Qué es LlamaIndex y qué problema resuelve | [`01-introduccion`](01-fundamentos/01-introduccion/) | `cargar_politicas.py`, `ver_nodo.py`, `buscar_politica.py` y `primera_aplicacion.py` |
| Instalación y configuración de modelos | [`02-instalacion`](01-fundamentos/02-instalacion/) | `modelos.py` y las comprobaciones de cada modelo |
| Tu primera consulta sobre documentos | [`03-primera-consulta`](01-fundamentos/03-primera-consulta/) | `consulta.py`, `cinco_preguntas.py` y las preguntas de prueba |
| Documentos, nodos, índices y motores: el mapa | [`04-conceptos`](01-fundamentos/04-conceptos/) | `traza.py` y las comparaciones de tamaños y modelos |

### Módulo 2. Carga e ingesta

| Lección | Carpeta | Qué lleva |
|---|---|---|
| Conectores de datos y lectores | [`01-conectores`](02-ingesta/01-conectores/) | Lectores de Markdown, CSV, Word y PDF |
| Trocear documentos: analizadores de nodos | [`02-troceado`](02-ingesta/02-troceado/) | Troceado por frases y por secciones, con solape |
| La tubería de ingesta y sus transformaciones | [`03-tuberia-de-ingesta`](02-ingesta/03-tuberia-de-ingesta/) | La tubería con caché y su reingesta |
| Metadatos que mejoran la recuperación | [`04-metadatos`](02-ingesta/04-metadatos/) | Versiones, categorías y el texto que ve el modelo |

### Módulo 3. Índices y almacenamiento

| Lección | Carpeta | Qué lleva |
|---|---|---|
| El índice vectorial | [`01-indice-vectorial`](03-indices/01-indice-vectorial/) | Vectores por dentro y la similitud del coseno |
| Almacenes vectoriales, de documentos y de chat | [`02-almacenes`](03-indices/02-almacenes/) | Los tres almacenes y sus medidas |
| Guardar y recargar un índice | [`03-persistencia`](03-indices/03-persistencia/) | Persistir, recargar y comprobar que responde igual |
| Otros índices y cuándo usarlos | [`04-otros-indices`](03-indices/04-otros-indices/) | Palabras clave, árbol de resúmenes y grafo |

### Módulo 4. Recuperación y respuesta

| Lección | Carpeta | Qué lleva |
|---|---|---|
| Recuperadores y modos de recuperación | [`01-recuperadores`](04-consulta/01-recuperadores/) | Búsqueda vectorial, filtros y fusión con BM25 |
| Motores de consulta y síntesis de la respuesta | [`02-motores-de-consulta`](04-consulta/02-motores-de-consulta/) | El prompt de síntesis y sus modos |
| Motores de chat con memoria | [`03-motores-de-chat`](04-consulta/03-motores-de-chat/) | Memoria, su límite y conversaciones separadas |
| Filtros, reordenación y encaminamiento | [`04-posprocesado`](04-consulta/04-posprocesado/) | Posprocesadores y decisión de departamento |
| Respuestas con citas | [`05-respuestas-con-citas`](04-consulta/05-respuestas-con-citas/) | Fuentes numeradas y su comprobación |

### Módulo 5. Agentes con herramientas

| Lección | Carpeta | Qué lleva |
|---|---|---|
| Agentes: herramientas, memoria y estado | [`01-agentes`](05-agentes/01-agentes/) | El bucle del agente, su esquema y la memoria entre preguntas |
| Herramientas propias y servidores MCP | [`02-herramientas`](05-agentes/02-herramientas/) | Nombres y descripciones propios, MCP, errores y permisos |
| Un agente que consulta varios índices | [`03-agente-sobre-datos`](05-agentes/03-agente-sobre-datos/) | Dos índices y una función, una batería y el tope de rondas |
| Patrones con varios agentes | [`04-varios-agentes`](05-agentes/04-varios-agentes/) | Traspasos entre dos agentes y su comparación con uno solo |

### Módulo 6. Flujos de trabajo

| Lección | Carpeta | Qué lleva |
|---|---|---|
| Flujos de trabajo dirigidos por eventos | [`01-flujos-de-trabajo`](06-flujos/01-flujos-de-trabajo/) | Los pasos como eventos, la rama de los urgentes y su comparación con un agente |
| Estado, ramas y bucles | [`02-estado-y-ramas`](06-flujos/02-estado-y-ramas/) | El estado compartido, el tope de reintentos y un paso probado sin modelo |
| Un flujo que procesa documentos de principio a fin | [`03-flujo-de-documentos`](06-flujos/03-flujo-de-documentos/) | Repartir, leer, etiquetar e indexar una carpeta con huella y sin repetir |
| Ejecutar un flujo como servicio | [`04-servir-un-flujo`](06-flujos/04-servir-un-flujo/) | El servidor oficial, las tres formas de pedirlo y las claves delante |

### Módulo 7. Datos estructurados

| Lección | Carpeta | Qué lleva |
|---|---|---|
| Salidas estructuradas | [`01-salidas-estructuradas`](07-extraccion/01-salidas-estructuradas/) | La forma que viaja con la petición, los campos que faltan y su revisión |
| Extraer campos de documentos | [`02-extraer-de-documentos`](07-extraccion/02-extraer-de-documentos/) | Veinte fichas, la hoja con lo correcto y los aciertos campo a campo |
| Tablas, gráficos y documentos complejos | [`03-tablas-y-graficos`](07-extraccion/03-tablas-y-graficos/) | La tabla del almacén leída como texto y como filas, y el gráfico como imagen |
| Consultar bases de datos en lenguaje natural | [`04-texto-a-sql`](07-extraccion/04-texto-a-sql/) | La base de la tienda, la descripción y los ejemplos, y el solo lectura |

### Módulo 8. Evaluación y calidad

| Lección | Carpeta | Qué lleva |
|---|---|---|
| Evaluar la recuperación y la respuesta | [`01-evaluar`](08-calidad/01-evaluar/) | `hit_rate` y `mrr` a mano y con el evaluador, el juez y el cambio de `top_k` |
| Construir un conjunto de preguntas de prueba | [`02-conjunto-de-pruebas`](08-calidad/02-conjunto-de-pruebas/) | Veinte casos anotados y los que cambian al ampliar la recuperación |
| Trazas e instrumentación | [`03-observabilidad`](08-calidad/03-observabilidad/) | Phoenix en local, veinte preguntas medidas y una traza leída |
| Privacidad y seguridad de los datos | [`04-privacidad`](08-calidad/04-privacidad/) | Limpiar antes de indexar, borrar de cada almacén y ejecutar sin conexión |
| Lista de comprobación antes de publicar | [`05-lista-de-comprobacion`](08-calidad/05-lista-de-comprobacion/) | Las verificaciones repetibles, dos fallos arreglados y lo que se firma |

### Prácticas y piezas reutilizables

Cada módulo termina en su carpeta `practicas/`: tres prácticas nuevas, distintas de las de la lección, con el enunciado al principio y las comprobaciones al final que fallan hasta que las resuelves. Su solución está en `soluciones/`.

| Módulo | Prácticas | Además |
|---|---|---|
| 1. Fundamentos | [`practicas/`](01-fundamentos/practicas/) | [`chuleta.md`](01-fundamentos/chuleta.md) de documentos, nodos e índices |
| 2. Ingesta | [`practicas/`](02-ingesta/practicas/) | [`chuleta.md`](02-ingesta/chuleta.md) de lectores, troceado y tubería |
| 3. Índices | [`practicas/`](03-indices/practicas/) | [`chuleta.md`](03-indices/chuleta.md) de índices y almacenes |
| 4. Consulta | [`practicas/`](04-consulta/practicas/) | [`chuleta.md`](04-consulta/chuleta.md) de recuperación y respuesta |
| 5. Agentes | [`practicas/`](05-agentes/practicas/) | [`chuleta.md`](05-agentes/chuleta.md) de herramientas, memoria y traspasos |
| 6. Flujos | [`practicas/`](06-flujos/practicas/) | [`chuleta.md`](06-flujos/chuleta.md) de eventos, estado y servidor |
| 7. Datos estructurados | [`practicas/`](07-extraccion/practicas/) | [`chuleta.md`](07-extraccion/chuleta.md) de formas, tablas y SQL |
| 8. Evaluación y calidad | [`practicas/`](08-calidad/practicas/) | [`chuleta.md`](08-calidad/chuleta.md) de métricas, trazas y limpieza |

En [`plantillas/`](plantillas/) hay tres piezas para llevarse a un proyecto propio, con sus pruebas en [`tests/`](tests/): un [cliente con reintentos y registro](plantillas/cliente_robusto.py), un [evaluador con su informe](plantillas/evaluador.py) y un [esqueleto de aplicación](plantillas/servicio_consultas.py). Ninguna necesita clave.

## Cómo se ejecuta el código

Los ficheros se ejecutan desde la carpeta de su lección, con el entorno del proyecto ya creado:

```bash
cd 01-fundamentos/01-introduccion
uv run python cargar_politicas.py
```

Y las prácticas, desde la raíz del repositorio:

```bash
uv run python 04-consulta/practicas/practica_1.py
```

Cuatro detalles que conviene saber antes de ejecutar:

- **Las rutas de los datos.** En este repositorio la carpeta `datos` está dos niveles arriba de cada lección, así que los ficheros la buscan desde su propia ruta. En tu proyecto, `datos` está al lado del script.
- **Los cuadernos.** Se ejecutan desde la carpeta de su lección, con el kernel del proyecto, y leen los datos de `../../datos`. Las celdas se ejecutan en orden: las que construyen el índice calculan los embeddings en el equipo y las que consultan el modelo llaman a la API.
- **Los ficheros que se generan.** Algunos ejemplos guardan su resultado (índices en disco, PDF de prueba, una caché de ingesta). No están en el repositorio: `.gitignore` los deja fuera.
- **Los tres ejemplos que piden más.** La lección de instalación también enseña la vía sin conexión con Ollama: se ejecuta con `uv sync --group local` y Ollama instalado y arrancado, y lo mismo hace la última celda de la lección de privacidad. El reordenador de la lección de posprocesado baja un modelo de `sentence-transformers` la primera vez: se ejecuta con `uv sync --group rerank`. La lección de trazas necesita además el servidor de Phoenix levantado en el puerto 6060.

## Lo que gasta saldo

Los ejemplos redactan con la API de OpenAI, así que hacen llamadas de verdad. Los embeddings se
calculan en tu equipo y no cuestan nada. Una pregunta breve suele costar una fracción de céntimo;
lo que suma son los ejemplos que preguntan varias veces.

| Carpeta | Llamadas | Qué esperar |
|---|---|---|
| `01-fundamentos/01-introduccion` | 2 ficheros, una pregunta cada uno | Una fracción de céntimo |
| `01-fundamentos/02-instalacion` | `comprobar_lenguaje.py` | Una fracción de céntimo |
| `01-fundamentos/03-primera-consulta` | 4 ficheros, uno con cinco preguntas | Unos céntimos |
| `01-fundamentos/04-conceptos` | 3 ficheros, uno conversa por turnos | Unos céntimos |
| `02-ingesta` | Un fichero en `02-troceado` y otro en `04-metadatos` | Una fracción de céntimo |
| `03-indices` | Los 4 ficheros de `04-otros-indices`, que resumen y extraen entidades | Varios céntimos |
| `04-consulta` | Casi todos los ficheros, y `03-motores-de-chat` pregunta por turnos | Unos céntimos por lección |
| `05-agentes` | Casi todos los ficheros; `bateria.py` y `comparar_equipos.py` hacen ocho preguntas cada uno | Unos céntimos por fichero |
| `06-flujos` | Casi todos los ficheros; `comparar.py` y `recorre.py` recorren varios mensajes | Unos céntimos por fichero; `mezcla.py` no gasta |
| `07-extraccion` | Todos menos los que preparan datos; `extraer.py` rellena veinte fichas y `comparar.py` compara las dos tablas | `02-extraer-de-documentos` es la que más gasta por ejecución: veinte llamadas |
| `08-calidad` | Los cuatro cuadernos y la lista de comprobación | Unos céntimos; `sin_conexion.py` no gasta nada |

El resto de carpetas se ejecuta sin llamar a ningún modelo: los conectores, el troceado, la
tubería, los índices, los almacenes, la recuperación y todas las prácticas. Las cuatro lecciones del
módulo 8 son cuadernos: se ejecutan celda a celda y las de medición son las que más llamadas hacen.
Consulta la tarifa vigente de tu proveedor antes de ejecutar lotes de preguntas.

## Cómo se comprueba

El flujo de GitHub está en [`.github/workflows/comprobar.yml`](.github/workflows/comprobar.yml) y hace esto, sin claves:

1. Instala las bibliotecas y descarga los datos.
2. Ejecuta las pruebas de [`tests/`](tests/): las piezas reutilizables, las prácticas y una revisión del repositorio.
3. Comprueba que las soluciones de las prácticas pasan y que sus enunciados fallan.
4. Compila todos los ficheros de las lecciones y analiza el código de las celdas de los cuadernos.

Los ejemplos que llaman a la API no se ejecutan en el flujo, porque necesitan una clave y gastan dinero: se comprueba que su código compila. Las prácticas y las pruebas usan respuestas escritas a mano y un modelo de mentira, así que se pueden ejecutar todas las veces que haga falta.

## Los datos: Brújula

Brújula es una tienda de material de montaña que no existe. Los datos son inventados y los trae `datos/descargar.py`, que baja el ZIP público del certificado y lo descomprime en `datos/`. El fichero `datos/LEEME.txt`, que viene en el ZIP, explica qué hay en cada carpeta. Los ejemplos usan las políticas de la tienda (`datos/politicas/`), el catálogo (`datos/productos.csv`), los pedidos (`datos/pedidos.csv`), sus líneas (`datos/lineas_pedido.csv`), el almacén (`datos/existencias.csv`), los mensajes (`datos/mensajes.csv`) y algún adjunto de `datos/adjuntos/` y `datos/buzon/` para las lecciones de documentos.

## Lo que no está aquí

Las lecciones del curso, sus vídeos, sus capturas y sus diagramas; los retos evaluables, con sus plantillas y sus soluciones; y el proyecto final del curso. Eso está en el campus, en el [itinerario de AI Engineering](https://certidevs.com/itinerarios/ai-engineering/).

## Licencia

El código se publica con la licencia [MIT](LICENSE), titular CertiDevs. Úsalo, cópialo y adáptalo.