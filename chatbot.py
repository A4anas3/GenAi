import os
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage
load_dotenv(dotenv_path=r"B:\GenAi\api.env")

model = ChatGoogleGenerativeAI(
    model="gemini-2.5-pro",
    api_key=os.getenv("GOOGLE_API_KEY")
)

chat_history = [
    SystemMessage(content="You are a helpful assistent")
    
]

while True:
    user_input = input("You: ")
    if user_input.lower() == "quit":
        break
    
    chat_history.append(HumanMessage(content=user_input))

   

    result = model.invoke(chat_history)
    chat_history.append(AIMessage(content=result.content))
    print("Chatbot:", result.content)

print(chat_history)

