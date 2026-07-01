from google import genai
from google.genai import types

client = genai.Client()

print("Chat started... write endchat to end")

chat = client.chats.create(
    model='gemini-2.5-flash-lite',
    config=types.GenerateContentConfig(
        system_instruction="Be a helpful, concise assistant." 
    )
)

userinput = input("You: ")

while userinput != "endchat":
    systemoutput = chat.send_message(userinput)
    print("Chatbot: ", systemoutput.text)
    userinput = input("You: ")