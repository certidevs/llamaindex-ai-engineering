from llama_index.core.llms import ChatMessage
from llama_index.core.storage.chat_store import SimpleChatStore

chat = SimpleChatStore()
chat.set_messages("pedido-56128", [ChatMessage(role="user", content="¿Dónde está?")])
chat.set_messages(
    "pedido-90436", [ChatMessage(role="user", content="Quiero cambiar la talla.")]
)
print("Conversación 56128:", chat.get_messages("pedido-56128")[0].content)
print("Conversación 90436:", chat.get_messages("pedido-90436")[0].content)
