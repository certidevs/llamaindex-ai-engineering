from llama_index.core import SimpleDirectoryReader

documentos = SimpleDirectoryReader("entrada", recursive=True).load_data()
print("Documentos:", len(documentos))
for documento in documentos:
    nombre = documento.metadata["file_name"]
    texto = documento.text[:24].replace("\n", " ")
    print(f"{nombre}: {len(documento.text)} caracteres")
    print(" ", texto)
