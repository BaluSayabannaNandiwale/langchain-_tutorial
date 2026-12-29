"""Stroutparser example."""

from langchain_huggingface import HuggingFaceEndpoint,ChatHuggingFace
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate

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

# Execute the chain or model and display the result.
prompt1=template1.invoke({'Topic':"The impact of climate change on agriculture"})

# Execute the chain or model and display the result.
results=model.invoke(prompt1)

# Execute the chain or model and display the result.
prompt2=template2.invoke({'text':results.content})

# Execute the chain or model and display the result.
results1=model.invoke(prompt2)
