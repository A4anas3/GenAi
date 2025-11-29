from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.output_parsers import JsonOutputParser
from langchain_core.prompts import PromptTemplate

from dotenv import load_dotenv
import os

# Load API key
load_dotenv(dotenv_path=r"B:\GenAi\api.env")
api_key = os.getenv("GOOGLE_API_KEY")

# Initialize Gemini model
model = ChatGoogleGenerativeAI(
    model="gemini-2.5-pro",
    api_key=api_key
)

# JSON parser
json_parser = JsonOutputParser()

# Prompt template
template = PromptTemplate(
    template='Write a 5-line summary of the following text in JSON format with a key "summary":\n{text}',
    input_variables=['text']
)


chain=template | model | json_parser


# Example text
text_to_summarize = "LangChain makes it easy to integrate language models into your Python code."

# Invoke chain
result = chain.invoke({'text': text_to_summarize})
print(result)
