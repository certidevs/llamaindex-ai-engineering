import json
from pathlib import Path
from textwrap import shorten
from base import indice
from llama_index.core.base.llms.types import ChatMessage, MessageRole
from llama_index.core.memory import Memory

memoria = Memory.from_defaults(token_limit=3000, session_id="cliente-1")
chat = indice.as_chat_engine(
    chat_mode="condense_plus_context", similarity_top_k=3, memory=memoria
)
chat.chat("¿Cuánto tarda una entrega a Canarias?")
datos = [{"role": m.role.value, "content": str(m.content)} for m in memoria.get_all()]
Path("conversacion.json").write_text(
    json.dumps(datos, ensure_ascii=False), encoding="utf-8"
)
print("guardados:", len(datos), "mensajes")
mensajes = [
    ChatMessage(role=MessageRole(d["role"]), content=d["content"])
    for d in datos
]
recuperada = Memory.from_defaults(
    token_limit=3000, session_id="cliente-1", chat_history=mensajes
)
chat2 = indice.as_chat_engine(
    chat_mode="condense_plus_context", similarity_top_k=3, memory=recuperada
)
print("recuperados:", len(recuperada.get_all()), "mensajes")
print(shorten(chat2.chat("¿Y cuánto cuesta?").response, width=120, placeholder="..."))
