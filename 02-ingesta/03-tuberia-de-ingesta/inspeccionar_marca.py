from llama_index.core import Document
from llama_index.core.node_parser import SentenceSplitter
from ingesta import MarcaProceso

documento = Document(text="Botas Aneto: 129,90 €", metadata={"categoria": "Calzado"})
nodos = SentenceSplitter(chunk_size=128, chunk_overlap=20).get_nodes_from_documents(
    [documento], show_progress=False
)
texto_original = nodos[0].text
marcados = MarcaProceso()(nodos)
print("Texto sin cambios:", marcados[0].text == texto_original)
print("Metadatos:", marcados[0].metadata)
