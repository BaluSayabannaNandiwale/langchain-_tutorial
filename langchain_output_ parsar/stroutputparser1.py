"""Stroutputparser1 example."""

from langchain_huggingface import HuggingFaceEndpoint,ChatHuggingFace
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

# Load API keys and other settings from the environment file.
load_dotenv()

# Configure the language model used by this example.
llm=HuggingFaceEndpoint(
    repo_id="tin",
    task=""
)

model=ChatHuggingFace(llm=llm)

#1 promts -> detailed report

# Define the prompt template and its input variables.
template1=PromptTemplate(
    Template="",
    input_variables=['topic']
)

#2 promts -> summary

# Define the prompt template and its input variables.
template2=PromptTemplate(
    template="",
    input_varibles=[]
)

# Configure the parser for structured model output.
parser=StrOutputParser()

# Build the LangChain runnable or processing chain.
chain= template1 | model | parser | template2 | model

# Execute the chain or model and display the result.
result=chain.invoke({'topic':'black hole'})

print(result)
