from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.messages import HumanMessage, SystemMessage
import os
from dotenv import load_dotenv

load_dotenv(dotenv_path=r"B:\GenAi\api.env")

# create prompt template
chat_template = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful {domain} expert."),
    ("human", "Explain this in simple words: {question}")
])

# load model
model = ChatGoogleGenerativeAI(
    model="gemini-2.5-pro",
    google_api_key=os.getenv("GOOGLE_API_KEY")
)

# format prompt
prompt = chat_template.format_messages(
    domain="AI",
    question="What is LangChain?"
)

# invoke model
response = model.invoke(prompt)
print(response.content)
