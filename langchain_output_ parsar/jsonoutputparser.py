"""Jsonoutputparser example."""

from langchain_huggingface import HuggingFaceEndpoint,ChatHuggingFace
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import JsonOutputParser, StrOutputParser

# Load API keys and other settings from the environment file.
load_dotenv()

# Configure the language model used by this example.
llm=HuggingFaceEndpoint(
    repo_id="tin",
    task=""
)

model=ChatHuggingFace(llm=llm)

# Configure the parser for structured model output.
parser=JsonOutputParser()

# Define the prompt template and its input variables.
template=PromptTemplate(
    template='',
    input_variables=[],
    partial_varibles={'format_instruction':parser.get_format_instrictions()}
)

# prompt=template.format()

# print(prompt)

# Execute the chain or model and display the result.
# result=model.invoke(prompt)
# print(result)

# final_result=parser.parse(result.content)
# print(final_result)
# print(type(final_result))

# Build the LangChain runnable or processing chain.
chain=template|model|parser

# Execute the chain or model and display the result.
results=chain.invoke({})
print(results)
