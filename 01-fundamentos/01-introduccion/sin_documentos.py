from dotenv import load_dotenv
from llama_index.llms.openai import OpenAIResponses

load_dotenv()
modelo = OpenAIResponses(model="gpt-6-luna", instructions=(
    "Responde en español y con frases breves, sin punto y coma. "
    "Usa solo la información disponible. "
    "Si falta un dato, dilo sin inventarlo."
))
print(modelo.complete("¿Cuánto cuesta devolver unas botas de Brújula?").text)
