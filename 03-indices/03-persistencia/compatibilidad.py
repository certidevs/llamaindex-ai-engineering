def comprobar_modelo(guardado, configurado):
    if guardado != configurado:
        raise ValueError(f"El índice requiere {guardado} y está configurado {configurado}")
