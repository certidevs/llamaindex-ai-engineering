from llama_index.core.schema import MetadataMode

from flujo_documentos import abrir_indice

indice = abrir_indice()
for nombre, info in sorted(indice.ref_doc_info.items()):
    print(f"{nombre:22} {len(info.node_ids)} nodos  {info.metadata['tipo']}")

extracto = indice.ref_doc_info["extracto-56135.pdf"]
nodo = indice.docstore.get_node(extracto.node_ids[0])
print("\nEl modelo recibe, del primer nodo del extracto:")
texto = nodo.get_content(metadata_mode=MetadataMode.LLM)
print("\n".join(texto.splitlines()[:7]))
