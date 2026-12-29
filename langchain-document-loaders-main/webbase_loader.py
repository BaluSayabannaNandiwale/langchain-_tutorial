"""Webbase Loader example."""

from langchain_community.document_loaders import WebBaseLoader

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
    template='Answer the following question \n {question} from the following text - \n {text}',
    input_variables=['question','text']
)

# Configure the parser for structured model output.
parser = StrOutputParser()

url = 'https://www.flipkart.com/apple-macbook-air-m2-16-gb-256-gb-ssd-macos-sequoia-mc7x4hn-a/p/itmdc5308fa78421'

# Configure the loader or text splitter.
loader = WebBaseLoader(url)

docs = loader.load()


# Build the LangChain runnable or processing chain.
chain = prompt | model | parser

# Execute the chain or model and display the result.
print(chain.invoke({'question':'What is the prodcut that we are talking about?', 'text':docs[0].page_content}))
