import asyncio
import shutil
import statistics
import time

from workflows import Context, step

from flujo_documentos import (
    ALMACEN,
    FlujoDocumentos,
    Leido,
    Resultado,
    abrir_indice,
    etiquetar,
)


class UnoAUno(FlujoDocumentos):
    @step(num_workers=1)
    async def indexar(self, ctx: Context, ev: Leido) -> Resultado:
        return await super().indexar(ctx, ev)


async def principal():
    await etiquetar("Una llamada antes de medir, para no contar la conexión")
    casos = [("De uno en uno", UnoAUno), ("De cuatro en cuatro", FlujoDocumentos)]
    mediciones = {nombre: [] for nombre, _ in casos}
    for vuelta in range(3):
        orden = casos if vuelta % 2 == 0 else list(reversed(casos))
        for nombre, clase in orden:
            shutil.rmtree(ALMACEN, ignore_errors=True)
            inicio = time.perf_counter()
            await clase(abrir_indice(), timeout=120).run(carpeta="entrada")
            mediciones[nombre].append(time.perf_counter() - inicio)
    for nombre, _ in casos:
        segundos = mediciones[nombre]
        mediana = statistics.median(segundos)
        muestras = ", ".join(f"{valor:.1f}" for valor in segundos)
        print(f"{nombre:20} mediana {mediana:5.1f} s ({muestras})")


if __name__ == "__main__":
    asyncio.run(principal())
