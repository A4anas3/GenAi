from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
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

# Step 1
promt1 = template1.invoke({'text': 'black hole'})
result1 = model.invoke(promt1)

# Step 2 (summarize again)
promt2 = template2.invoke({'text': result1.content})
result2 = model.invoke(promt2)

print(result2.content)
