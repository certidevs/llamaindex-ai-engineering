import json
import statistics
import subprocess
import sys

creaciones = []
recargas = []
for _ in range(3):
    creada = subprocess.check_output([sys.executable, "indexar.py"], text=True)
    cargada = subprocess.check_output([sys.executable, "recargar.py"], text=True)
    creaciones.append(json.loads(creada))
    recargas.append(json.loads(cargada))

mediana_creacion = statistics.median(x["segundos"] for x in creaciones)
mediana_recarga = statistics.median(x["segundos"] for x in recargas)
print(
    f"Creación mediana: {mediana_creacion:.2f} s | "
    f"{creaciones[-1]['nodos']} nodos | {creaciones[-1]['lotes']} lotes"
)
print(
    f"Recarga mediana: {mediana_recarga:.2f} s | "
    f"{recargas[-1]['nodos']} nodos | {recargas[-1]['lotes']} lotes"
)
