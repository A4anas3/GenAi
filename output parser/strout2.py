from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
import os

# Load API key
load_dotenv(dotenv_path=r"B:\GenAi\api.env")
api_key = os.getenv("GOOGLE_API_KEY")  # Make sure your env has GOOGLE_API_KEY

# Initialize Gemini model
model = ChatGoogleGenerativeAI(
    model="gemini-2.5-pro",  # or "gemini-1.5" depending on your access
    api_key=api_key
)

# Prompt templates
template1 = PromptTemplate(
    template='Write a 5-line summary on the following text:\n{text}',
    input_variables=['text']
)

template2 = PromptTemplate(
    template='Write a 5-line summary on the following text:\n{text}',
    input_variables=['text']
)

parser=StrOutputParser()

chain=template1 | model | parser | template2 | model |parser

result=chain.invoke({'text':'black hole'})
print(result)