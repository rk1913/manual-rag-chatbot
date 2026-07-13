import requests
import json

from config import API_KEY,MODEL,BASE_URL
from prompt import promptbuilder

class LLMClient:
    def __init__(self):
        self.api_key = API_KEY
        self.model = MODEL
        self.base_url = BASE_URL
    def generate(self,system_prompt,user_prompt):
        url = f"{self.base_url}/{self.model}:generateContent?key={self.api_key}"
        prompt = promptbuilder(system_prompt).build(user_prompt)
        body = {
            "contents":[{
                "parts":[{
                    "text" : prompt
                }]
            }]
        }

        response = requests.post(url,json = body)
        if response.status_code != 200:
            print(response.text)
            return None
        data = response.json()
        answer = (
            data["candidates"][0]["content"]["parts"][0]["text"]
        )
        return answer


