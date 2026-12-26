from base import indice

pregunta = "¿Cuánto cuesta devolver unas botas por un motivo distinto a cambiar la talla?"
motor = indice.as_query_engine(similarity_top_k=3, streaming=True)
respuesta = motor.query(pregunta)
print("Respuesta:", end=" ")
for trozo in respuesta.response_gen:
    print(f"[{trozo}]", end="", flush=True)
print("\nfuentes:", len(respuesta.source_nodes))
