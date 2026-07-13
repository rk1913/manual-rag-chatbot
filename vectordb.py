import chromadb
class vectorstore:
    def __init__(self,db_path = "chroma_db"):
        self.client = chromadb.PersistentClient(path = db_path)
        self.collection = self.client.get_or_create_collection(name = "documents")
    def add(self,ids,documents,embeddings):
        self.collection.add(ids= ids,
                            documents = documents,
                            embeddings = embeddings)
        
    def search(self,query_embedding,top_k = 3):
        result = self.collection.query(
            query_embeddings = [query_embedding],
            n_results = top_k
        )
        return result
    def delete(self,ids):
        self.collection.delete(ids= ids)   
