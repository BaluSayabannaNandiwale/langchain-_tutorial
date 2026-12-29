"""Structuredoutputparser example."""

from langchain_huggingface import HuggingFaceEndpoint,ChatHuggingFace
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser,JsonOutputParser
from langchain.output_parsers import StructuredOutputParser,ResponseSchema

# Load API keys and other settings from the environment file.
load_dotenv()


# Configure the language model used by this example.
llm=HuggingFaceEndpoint(
    repo_id="tin",
    task=""
)

model=ChatHuggingFace(llm=llm)

schema=[
    ResponseSchema(name='fact_1',desciption=''),
    ResponseSchema(name='fact_1',desciption=''),
    ResponseSchema(name='fact_1',desciption=''),
    
]

parser =StructuredOutputParse.from_reponse_schemas(schema)

# Define the prompt template and its input variables.
template=PromptTemplate(
    template='',
    input_variables=[],
    partial_variables={}
)

# Build the LangChain runnable or processing chain.
chain=template|model|parser

# Execute the chain or model and display the result.
result=chain.invoke({})

print(result)
