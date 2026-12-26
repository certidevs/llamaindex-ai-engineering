from llama_index.embeddings.fastembed import FastEmbedEmbedding

class EmbeddingContador(FastEmbedEmbedding):
    lotes: int = 0
    consultas: int = 0

    def _get_text_embeddings(self, texts):
        self.lotes += 1
        return super()._get_text_embeddings(texts)

    def _get_query_embedding(self, query):
        self.consultas += 1
        return super()._get_query_embedding(query)
