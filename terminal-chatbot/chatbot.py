from google import genai
from google.genai import types

client = genai.Client()

config = types.GenerateContentConfig(
    system_instruction="You are a concise, friendly coding tutor.",
    temperature=0.7,  
)

chat = client.chats.create(
    model="gemini-3.8-flash",
    config=config,
)

print("Chatbot ready! Type 'quit' to exit.\n")

while True:
    user_input = input("You: ")
    if user_input.lower() in ["quit", "exit"]:
        break

    response = chat.send_message(user_input)
    print(f"\nAI: {response.text}\n")