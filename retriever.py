from embedding import Embedding
from vectordb import vectorstore

class Retriever:
    def __init__(self):
        self.embedding = Embedding()
        self.vector_store = vectorstore()
    def retrieve(self, query, top_k=3):
        query_embedding = self.embedding.embed(query)
        answer = self.vector_store.search(query_embedding, top_k)
        return answer


