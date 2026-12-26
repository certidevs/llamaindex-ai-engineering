import asyncio
import shutil

from workflows.errors import WorkflowCancelledByUser

from flujo_documentos import ALMACEN, Resultado, abrir_indice
from tiempos import UnoAUno


async def principal():
    shutil.rmtree(ALMACEN, ignore_errors=True)
    handler = UnoAUno(abrir_indice(), timeout=120).run(carpeta="entrada")
    hechos = 0
    async for evento in handler.stream_events():
        if isinstance(evento, Resultado) and evento.estado == "añadido":
            hechos += 1
            print(f"añadido  {evento.nombre}")
            if hechos == 4:
                print("Se corta aquí, a mitad de la carpeta")
                await handler.cancel_run()
    try:
        await handler
    except WorkflowCancelledByUser:
        pass
    print(f"Guardados en disco: {len(abrir_indice().ref_doc_info)}")


if __name__ == "__main__":
    asyncio.run(principal())
