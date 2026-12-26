import json
import sys
import tracemalloc
from time import perf_counter
from llama_index.core import StorageContext

total = int(sys.argv[1])
tracemalloc.start()
inicio = perf_counter()
contexto = StorageContext.from_defaults(persist_dir=f"medidas/{total}")
segundos = perf_counter() - inicio
vectores = len(contexto.vector_store._data.embedding_dict)
_, pico = tracemalloc.get_traced_memory()
tracemalloc.stop()
print(json.dumps({"segundos": segundos, "mib_python": pico / 1024**2, "vectores": vectores}))
