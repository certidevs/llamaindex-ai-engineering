from pathlib import Path
import shutil

AQUI = Path(__file__).resolve().parent
DATOS = AQUI.parents[1] / "datos"

entrada = Path("entrada")
for carpeta in ("politicas", "catalogo", "fichas", "pedidos"):
    (entrada / carpeta).mkdir(parents=True, exist_ok=True)
shutil.copy(DATOS / "politicas/devoluciones.md", entrada / "politicas/devoluciones.md")
shutil.copy(DATOS / "productos.csv", entrada / "catalogo/productos.csv")
