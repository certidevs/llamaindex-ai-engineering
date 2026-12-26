from dotenv import load_dotenv
from llama_index.core import Settings
from llama_index.core.callbacks import CallbackManager, LlamaDebugHandler
from llama_index.llms.openai import OpenAIResponses

load_dotenv()
llama_debug = LlamaDebugHandler(print_trace_on_end=False)
callback_manager = CallbackManager([llama_debug])
Settings.callback_manager = callback_manager
modelo_lenguaje = OpenAIResponses(
    model="gpt-6-luna",
    reasoning_options={"effort": "none"},
    max_output_tokens=600,
    callback_manager=callback_manager,
    instructions=(
        "Responde en español. Usa solo la información disponible y, si falta un dato, "
        "dilo sin inventarlo."
    ),
)
Settings.llm = modelo_lenguaje
