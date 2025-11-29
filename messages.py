from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage
import os
from dotenv import load_dotenv
load_dotenv(dotenv_path=r"B:\GenAi\api.env")

model=ChatGoogleGenerativeAI(
    model="gemini-2.5-pro",
    api_key=os.getenv("GOOGLE_API_KEY")
)
messages = [
    SystemMessage(content="You are a helpful assistent"),
    HumanMessage(content='Tell me about Langchain')
    ]
result=model.invoke(messages)
messages.append(AIMessage(content=result.content))
print(messages)