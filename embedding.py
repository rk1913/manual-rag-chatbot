import requests
import json
from config import API_KEY,EMBEDDING_MODEL,BASE_URL
class Embedding:
    def __init__(self):
        self.api_key = API_KEY
        self.base_url = BASE_URL
        self.embedding_model = EMBEDDING_MODEL
    def embed(self,text):
        url = f"{self.base_url}/{self.embedding_model}:embedContent?key={self.api_key}"
        body = {
            "model" : f"models/{self.embedding_model}",
            "content" : {
                "parts" : [{
                    "text" : text
                }]
            }
        }
        response = requests.post(url,json = body)
        if response.status_code != 200:
            print(response.text)
            return None
        data = response.json()
        embedding = data["embedding"]["values"]
        return embedding

    
