"""Simple Chain example."""

from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

# Load API keys and other settings from the environment file.
load_dotenv()

# Define the prompt template and its input variables.
prompt=PromptTemplate(
    template='generate 5 interesting {topic}',
    input_variables=['topic']
)

# Configure the language model used by this example.
model=ChatOpenAI()

# Configure the parser for structured model output.
parser=StrOutputParser()

# Build the LangChain runnable or processing chain.
chain=prompt|model|parser

# Execute the chain or model and display the result.
result=chain.invoke({'topic':'cricket'})


print(result)

chain.get_graph().print_ascii()
