from llm import LLMClient
from retriever import Retriever
from memory import memory

class Ragengine:
    def __init__(self):
        self.llm = LLMClient()
        self.retriever = Retriever()
        self.memory = memory()
    def chat(self,system_prompt,user_question):
        result = self.retriever.retrieve(user_question)
        context = "\n".join(result["documents"][0])
        history = self.memory.get_history()
        history_text = ""
        for message in history:
            history_text += f"{message["role"]},{message["message"]}\n"
        final_prompt = f"""
retrived_context : {context},
conversation_history : {history_text},
question : {user_question}
"""
        answer = self.llm.generate(system_prompt,final_prompt)
        self.memory.add("user",user_question)
        self.memory.add("answer",answer)
        return answer
    
            




