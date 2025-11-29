from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.output_parsers import PydanticOutputParser
from pydantic import BaseModel, Field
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
class Person(BaseModel):
    name: str = Field(description='Name of the person')
    age: int = Field(gt=18, description='Age of the person')
    city: str = Field(description='Name of the city the person belongs to')
    
# JSON parser
parser = PydanticOutputParser(pydantic_object=Person)

# Prompt template
template = PromptTemplate(
    template='Generate the name, age and city of a fictional {place} person \n {format_instruction}',
    input_variables=['place'],
    partial_variables={'format_instruction':parser.get_format_instructions()}
)


chain=template | model | parser




# Invoke chain
result = chain.invoke({'place': "sri lanka"})
print(result)
