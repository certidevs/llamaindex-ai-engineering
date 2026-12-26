from pathlib import Path
from fichas import cargar_fichas
from ingesta import ejecutar

catalogo = cargar_fichas(4)
if not Path("cache_ingesta").exists():
    ejecutar(cargar_fichas())
actuales = [catalogo[0], catalogo[1], catalogo[3]]
actuales[1].set_content(actuales[1].text.replace("164,50", "129,90"))
tuberia, nodos = ejecutar(actuales)
ids_actuales = {ficha.id_ for ficha in actuales}
ids_almacen = set(tuberia.docstore.docs)
print("Nodos nuevos:", len(nodos))
print("Fichas actuales:", len(ids_actuales))
print("Registros del almacén:", len(ids_almacen))
print("Ficha huérfana:", sorted(ids_almacen - ids_actuales))
