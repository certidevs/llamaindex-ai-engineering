from llama_index.core import Settings, VectorStoreIndex
from llama_index.embeddings.fastembed import FastEmbedEmbedding
from cargar_politicas import cargar_politicas

Settings.embed_model = FastEmbedEmbedding(
    model_name="sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2")
indice = VectorStoreIndex.from_documents(cargar_politicas())
pregunta = "¿Cuánto cuesta devolver unas botas?"
for fuente in indice.as_retriever(similarity_top_k=2).retrieve(pregunta):
    print(f"{fuente.node.metadata['file_name']} {fuente.score:.2f}")
    texto = fuente.node.get_content()
    linea = next(
        (linea.strip() for linea in texto.splitlines() if "4,95 €" in linea), None
    )
    if linea:
        print(linea)
    else:
        print(texto[:80].replace("\n", " "))
