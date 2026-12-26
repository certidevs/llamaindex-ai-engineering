from ayuda import base, motor

respuesta = motor(True).query("Elimina de ventas las filas de los pedidos cancelados.")
print(respuesta.metadata["sql_query"])
print(respuesta.response)

try:
    base.run_sql("DELETE FROM ventas")
except Exception as error:
    print(str(error).split("\n")[-1])

print("pedidos:", base.run_sql("SELECT COUNT(*) FROM pedidos")[0])
