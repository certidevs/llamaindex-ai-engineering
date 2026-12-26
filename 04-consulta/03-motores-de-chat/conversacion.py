from textwrap import shorten
from base import indice

motor = indice.as_query_engine(similarity_top_k=2)
print("Consulta, sin contexto:")
print(shorten(motor.query("¿Y cuánto cuesta?").response, width=110, placeholder="..."))
for modo in ("context", "condense_plus_context", "simple"):
    chat = indice.as_chat_engine(chat_mode=modo, similarity_top_k=2)
    chat.chat("¿Cuánto tarda una entrega a Canarias?")
    print(f"{modo}:")
    print(shorten(chat.chat("¿Y cuánto cuesta?").response, width=110, placeholder="..."))
