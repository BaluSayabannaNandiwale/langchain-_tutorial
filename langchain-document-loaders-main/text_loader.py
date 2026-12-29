"""Text Loader example."""

from langchain_community.document_loaders import TextLoader

from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv

# Load API keys and other settings from the environment file.
load_dotenv()

# Configure the language model used by this example.
model = ChatOpenAI()

# Define the prompt template and its input variables.
prompt = PromptTemplate(
    template='Write a summary for the following poem - \n {poem}',
    input_variables=['poem']
)

# Configure the parser for structured model output.
parser = StrOutputParser()

# Configure the loader or text splitter.
loader = TextLoader('cricket.txt', encoding='utf-8')

docs = loader.load()

print(type(docs))

print(len(docs))

print(docs[0].page_content)

print(docs[0].metadata)

# Build the LangChain runnable or processing chain.
chain = prompt | model | parser

# Execute the chain or model and display the result.
print(chain.invoke({'poem':docs[0].page_content}))
