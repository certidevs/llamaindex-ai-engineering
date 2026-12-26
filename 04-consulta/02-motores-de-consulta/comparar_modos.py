import statistics
import time
from textwrap import shorten
from base import indice
from llama_index.core import Settings
from llama_index.core.callbacks import CallbackManager, TokenCountingHandler

pregunta = "¿Cuánto cuesta devolver unas botas por un motivo distinto a cambiar la talla?"
repeticiones = 3
for modo in ("simple_summarize", "refine", "compact", "no_text"):
    contador = TokenCountingHandler()
    Settings.callback_manager = CallbackManager([contador])
    motor = indice.as_query_engine(similarity_top_k=3, response_mode=modo)
    duraciones = []
    respuesta = None
    for _ in range(repeticiones):
        inicio = time.perf_counter()
        respuesta = motor.query(pregunta)
        duraciones.append(time.perf_counter() - inicio)
    llamadas = len(contador.llm_token_counts) // repeticiones
    tokens = round(contador.total_llm_token_count / repeticiones)
    mediana = statistics.median(duraciones)
    print(
        f"{modo}: mediana {mediana:.1f} s, {llamadas} llamadas por consulta, "
        f"{tokens} tokens estimados por consulta"
    )
    print("  Respuesta:", shorten(str(respuesta.response), width=70, placeholder="..."))
