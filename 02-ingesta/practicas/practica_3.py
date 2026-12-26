"""Práctica 3. Una tubería de ingesta que no repite trabajo.

La tubería recuerda lo que ya ha procesado: la segunda pasada sobre los mismos documentos no
debería volver a crear nodos. Aquí se monta la tubería, se ejecuta dos veces y se comprueba
que el almacén de documentos guarda lo que toca.

Resuélvela y ejecútala desde la raíz del repositorio:

    uv run python 02-ingesta/practicas/practica_3.py

Termina en `comprobar()`, que falla mientras quede alguna función sin resolver.
"""

from pathlib import Path

from llama_index.core import SimpleDirectoryReader
from llama_index.core.ingestion import IngestionPipeline
from llama_index.core.node_parser import SentenceSplitter
from llama_index.core.schema import TransformComponent
from llama_index.core.storage.docstore import SimpleDocumentStore


def datos() -> Path:
    for carpeta in Path(__file__).resolve().parents:
        if (carpeta / "datos" / "politicas").is_dir():
            return carpeta / "datos"
    raise FileNotFoundError("No hay datos: ejecuta antes uv run python datos/descargar.py")


def documentos():
    """Devuelve los documentos de `datos/politicas`, uno por fichero."""
    return SimpleDirectoryReader(
        datos() / "politicas",
        file_metadata=lambda ruta: {"file_name": Path(ruta).name},
    ).load_data()


class MarcaOrigen(TransformComponent):
    """Añade a cada nodo el nombre del fichero del que viene, con la clave `origen`."""

    def __call__(self, nodes, **kwargs):
        # TODO: escribe en metadata["origen"] el file_name del nodo y devuelve la lista.
        raise NotImplementedError("Pendiente: marca el origen en MarcaOrigen")


def crear_tuberia():
    """Devuelve una tubería con el troceado y la marca de origen."""
    # TODO: construye IngestionPipeline con transformations=[SentenceSplitter(...),
    # MarcaOrigen()], docstore=SimpleDocumentStore() y
    # docstore_strategy="duplicates_only".
    raise NotImplementedError("Pendiente: monta la tubería en crear_tuberia()")


def comprobar() -> None:
    politicas = documentos()
    tuberia = crear_tuberia()
    assert isinstance(tuberia, IngestionPipeline), "crear_tuberia() debería devolver una tubería"

    primera = tuberia.run(documents=politicas)
    assert primera, "La primera pasada no ha devuelto nodos"
    assert all(nodo.metadata.get("origen") for nodo in primera), (
        "Los nodos han perdido la marca de origen: revisa la transformación"
    )
    assert {nodo.metadata["origen"] for nodo in primera} == {
        d.metadata["file_name"] for d in politicas
    }, "La marca de origen no coincide con los ficheros cargados"

    guardados = list(tuberia.docstore.docs.values())
    assert guardados, "La tubería no ha guardado nada en el almacén de documentos"

    segunda = tuberia.run(documents=politicas)
    assert len(segunda) == 0, (
        f"La segunda pasada ha creado {len(segunda)} nodos nuevos: la tubería no está "
        "reconociendo los documentos que ya procesó"
    )

    otra_vez = tuberia.run(documents=politicas[:1])
    assert len(otra_vez) == 0, "Un documento que ya está en el almacén no debería repetirse"

    nuevos = politicas + politicas
    sin_duplicar = tuberia.run(documents=nuevos)
    assert len(sin_duplicar) == 0, (
        "Pasando el mismo documento dos veces en una pasada, la tubería debería notar "
        "que ya lo tiene"
    )


if __name__ == "__main__":
    comprobar()
    print("Práctica superada.")