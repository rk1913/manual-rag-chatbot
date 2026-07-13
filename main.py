from rag import Ragengine

rag = Ragengine()

system_prompt = """
You are an AI tutor.

Answer ONLY from the retrieved context.

If the answer is not found in the retrieved context, reply:
"I don't know based on the provided documents."
"""

print("=" * 50)
print("        MANUAL RAG CHATBOT")
print("=" * 50)

while True:

    question = input("\nYou: ")

    if question.lower() == "exit":
        print("\nGoodbye!")
        break

    answer = rag.chat(system_prompt, question)

    print(f"\nAI: {answer}")

