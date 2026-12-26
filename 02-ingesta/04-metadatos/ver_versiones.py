from pathlib import Path

from versiones import cargar_documentos

versiones = [
    documento
    for documento in cargar_documentos()
    if documento.metadata["tipo"] == "devoluciones"
]
for documento in versiones:
    print("ID:", Path(documento.id_).name)
    print("Metadatos:", documento.metadata)
    print("Título del texto:", documento.text.splitlines()[0])
print("Mismo texto:", versiones[0].text == versiones[1].text)
