import json

from openai import OpenAI

import modelos
from destinos import Envios, politica

respuesta = OpenAI().responses.parse(
    model="gpt-6-luna", input=politica, text_format=Envios
)
esquema = respuesta.text.format.schema_
print(json.dumps(esquema["$defs"]["Destino"], ensure_ascii=False))
print("esfuerzo:", respuesta.reasoning.effort)
print(respuesta.output_parsed.destinos[0])
