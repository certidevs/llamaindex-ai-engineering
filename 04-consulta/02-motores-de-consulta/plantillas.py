from llama_index.core import get_response_synthesizer
from base import indice

pregunta = "¿Cuánto cuesta devolver unas botas por un motivo distinto a cambiar la talla?"
nodos = indice.as_retriever(similarity_top_k=2).retrieve(pregunta)
contexto = "\n".join(nodo.node.text for nodo in nodos)
simple = get_response_synthesizer(response_mode="simple_summarize")
prompt = simple.get_prompts()["text_qa_template"].format(
    context_str=contexto, query_str=pregunta
)
print("fragmentos en contexto:", len(nodos))
print("== simple_summarize ==")
print("\n".join(prompt.splitlines()[:8]))
print("...")
print("\n".join(prompt.splitlines()[-2:]))
refine = get_response_synthesizer(response_mode="refine")
prompt = refine.get_prompts()["refine_template"].format(
    query_str=pregunta,
    existing_answer="La recogida cuesta 4,95 €.",
    context_msg=nodos[-1].node.text,
)
print("== refine, siguiente fragmento ==")
print("\n".join(prompt.splitlines()[:6]))
