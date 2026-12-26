from llama_index.tools.google import GmailToolSpec

for herramienta in GmailToolSpec().to_tool_list():
    print(herramienta.metadata.name)
