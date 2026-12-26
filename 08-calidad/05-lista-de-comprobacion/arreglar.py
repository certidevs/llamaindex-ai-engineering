import subprocess
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent

(AQUI / "revision_config.py").write_text(
    "TOP_K = 4\nTRAZAS_ACTIVAS = True\n",
    encoding="utf-8",
)
print("Arreglos: top_k de 3 a 4, instrumentación apagada a activa")
subprocess.run([sys.executable, str(AQUI / "revisar.py")], check=True)
