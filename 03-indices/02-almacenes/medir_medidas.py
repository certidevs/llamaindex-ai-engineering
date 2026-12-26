import json
import statistics
import subprocess
import sys

for total in (1_000, 20_000):
    muestras = []
    for _ in range(3):
        salida = subprocess.check_output(
            [sys.executable, "medir_una.py", str(total)], text=True
        )
        muestras.append(json.loads(salida))
    tiempo = statistics.median(muestra["segundos"] for muestra in muestras)
    memoria = statistics.median(muestra["mib_python"] for muestra in muestras)
    vectores = muestras[-1]["vectores"]
    if tiempo < 10:
        escala = "unos segundos"
    elif tiempo < 60:
        escala = "decenas de segundos"
    else:
        escala = "minutos"
    cantidad = f"{total:,}".replace(",", ".")
    vectores_texto = f"{vectores:,}".replace(",", ".")
    print(
        f"{cantidad} trozos: mediana de {escala}, "
        f"{memoria:.1f} MiB de Python, {vectores_texto} vectores"
    )
