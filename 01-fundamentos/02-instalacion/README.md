# Instalación y configuración de modelos

`modelos.py` es el fichero de configuración que importan las lecciones siguientes; `comprobar_lenguaje.py`,
`comprobar_embeddings.py` y `sin_embeddings.py` prueban cada modelo por separado y
`comprobar_local.py` repite las pruebas con Ollama.
`sin_embeddings.py` necesita el adaptador que falta en este repositorio: ejecútalo con
`uv run --with llama-index-embeddings-openai python sin_embeddings.py`.
Solo `comprobar_lenguaje.py` llama a la API y gasta saldo; para `comprobar_local.py` añade antes
`uv sync --group local` y ten Ollama arrancado con los dos modelos de la lección.
