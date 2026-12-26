from pathlib import Path
from llama_index.core import SimpleDirectoryReader, VectorStoreIndex
from llama_index.llms.openai import OpenAIResponses

from modelos import configurar_embeddings

AQUI = Path(__file__).resolve().parent
DATOS = AQUI.parents[1] / "datos"

configurar_embeddings()
documentos = SimpleDirectoryReader(
    DATOS / "politicas", file_metadata=lambda ruta: {"file_name": Path(ruta).name}
).load_data()
indice = VectorStoreIndex.from_documents(documentos)
modelo_del_motor = OpenAIResponses(
    model="gpt-6.1-terra",
    context_window=8192,
    reasoning_options={"effort": "none"},
    max_output_tokens=600,
    instructions=(
        "Responde en español con el contexto proporcionado. "
        "Si falta un dato, no lo inventes."
    ),
)
print("Settings.llm global: gpt-6-luna")
print("llm explícito del motor: gpt-6.1-terra")
motor = indice.as_query_engine(llm=modelo_del_motor, similarity_top_k=1)
print(motor.query("¿Cuánto cuesta devolver por un motivo que no sea cambiar la talla?"))
