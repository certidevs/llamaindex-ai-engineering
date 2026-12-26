import shutil
from statistics import median
from time import perf_counter
from ingesta import CACHE, ejecutar

medidas = []
for _ in range(3):
    shutil.rmtree(CACHE, ignore_errors=True)
    inicio = perf_counter()
    _, primero = ejecutar()
    tiempo_primero = perf_counter() - inicio
    inicio = perf_counter()
    _, segunda = ejecutar()
    tiempo_segundo = perf_counter() - inicio
    medidas.append((tiempo_primero, tiempo_segundo))
print(f"Primera: {len(primero)} nodos nuevos")
print(f"Segunda: {len(segunda)} nodos nuevos")
print(f"Mediana primera: alrededor de {median(x[0] for x in medidas):.0f} s")
print(f"Mediana segunda: alrededor de {median(x[1] for x in medidas):.0f} s")
print("Texto:", primero[0].text)
print("Metadatos:", primero[0].metadata)
print("Dimensión del embedding:", len(primero[0].embedding))
