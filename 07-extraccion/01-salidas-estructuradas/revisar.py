from destinos import politica
from modelos import modelo_lenguaje
from rango import Envios


def revisar(destinos):
    avisos = []
    for d in destinos:
        for precio in (d.precio_euros, d.urgente_euros):
            if f"{precio:.2f}".replace(".", ",") + " €" not in politica:
                avisos.append(f"{d.zona[:8]}: {precio} no está en la política")
    return avisos


filas = modelo_lenguaje.as_structured_llm(Envios).complete(politica).raw.destinos
print(*revisar(filas), sep="\n")
canarias = filas[-1].model_copy(update={"precio_euros": 4.95, "urgente_euros": 8.95})
print(canarias.zona[:8], canarias.precio_euros, canarias.urgente_euros, revisar([canarias]))
