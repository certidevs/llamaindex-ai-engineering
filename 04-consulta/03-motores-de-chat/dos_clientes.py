from textwrap import shorten
from base import indice
from llama_index.core.memory import Memory
from llama_index.core.storage.chat_store.sql import SQLAlchemyChatStore

almacen = SQLAlchemyChatStore(table_name="conversaciones")
memorias = {
    "cliente-1": Memory.from_defaults(
        token_limit=3000, chat_store=almacen, session_id="cliente-1"
    ),
    "cliente-2": Memory.from_defaults(
        token_limit=3000, chat_store=almacen, session_id="cliente-2"
    ),
}
chats = {
    clave: indice.as_chat_engine(
        chat_mode="condense_plus_context", similarity_top_k=3, memory=memoria
    )
    for clave, memoria in memorias.items()
}
chats["cliente-1"].chat("¿Cuánto tarda una entrega a Canarias?")
chats["cliente-2"].chat("¿Cuántos años dura la garantía?")
chats["cliente-1"].chat("¿Y cuánto cuesta?")
for clave, memoria in memorias.items():
    print(clave, "mensajes:", len(memoria.get_all()))
    for mensaje in memoria.get_all():
        print(
            " ", mensaje.role.value, "|",
            shorten(str(mensaje.content), width=58, placeholder="..."),
        )
