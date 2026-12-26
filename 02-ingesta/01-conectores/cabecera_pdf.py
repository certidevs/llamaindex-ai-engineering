from llama_index.core import SimpleDirectoryReader

documentos = SimpleDirectoryReader("entrada", recursive=True).load_data()
for documento in documentos:
    if documento.metadata["file_name"] == "pedidos.pdf":
        cabecera = documento.text.splitlines()[0]
        print("Página", documento.metadata["page_label"], "|", cabecera)
