from ayuda import motor

for con_ayuda in (False, True):
    respuesta = motor(con_ayuda).query("¿Cuántos pedidos salieron ayer?")
    print("Con ayuda" if con_ayuda else "Solo el esquema")
    print(respuesta.metadata["sql_query"])
    print(respuesta.response.split("\n")[0])
