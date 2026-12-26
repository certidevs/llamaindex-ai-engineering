from textwrap import shorten
from base import indice
from llama_index.core.memory import Memory

memoria = Memory.from_defaults(token_limit=80, session_id="prueba-limite")
chat = indice.as_chat_engine(chat_mode="context", similarity_top_k=2, memory=memoria)
for pregunta in (
    "¿Cuántos años dura la garantía?",
    "¿Cuánto tarda una entrega a Canarias?",
    "¿Cuánto cuesta devolver unas botas por un motivo distinto a cambiar la talla?",
):
    chat.chat(pregunta)
print("historial completo:", len(memoria.get_all()))
print("turnos activos:")
for mensaje in memoria.get():
    print(
        " ", mensaje.role.value, "|",
        shorten(str(mensaje.content), width=58, placeholder="..."),
    )
