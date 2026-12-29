"""Conditon Chain example."""

from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser,PydanticOutputParser

from langchain_anthropic import ChatAnthropic

from langchain_schema.runnable import RunnableParallel
from pydantic import BaseModel,Field
from typing import Literal


# Load API keys and other settings from the environment file.
load_dotenv()

# Configure the language model used by this example.
model=ChatOpenAI()

# Configure the parser for structured model output.
parser =StrOutputParser()

class Feedback(BaseModel):
    sentiment:Literal[]

# Define the prompt template and its input variables.
prompt1=PromptTemplate(
    template=""
)

# Build the LangChain runnable or processing chain.
classfier_chain=prompt1|model|parser

print(classfier_chain.imvoke({}))
