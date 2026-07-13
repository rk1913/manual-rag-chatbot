class promptbuilder:
    def __init__(self,system_prompt):
        self.system_prompt = system_prompt
    def build(self,user_prompt):
        prompt = f"""system : {self.system_prompt} , user : {user_prompt}"""
        return prompt
            
        