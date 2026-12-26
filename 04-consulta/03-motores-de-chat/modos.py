from base import indice
from llama_index.core import Settings
from llama_index.core.callbacks import CallbackManager, TokenCountingHandler

for modo in ("context", "condense_plus_context", "simple"):
    contador = TokenCountingHandler()
    Settings.callback_manager = CallbackManager([contador])
    chat = indice.as_chat_engine(chat_mode=modo, similarity_top_k=2)
    chat.chat("¿Cuánto tarda una entrega a Canarias?")
    chat.chat("¿Y cuánto cuesta?")
    print(modo, "llamadas:", len(contador.llm_token_counts))
