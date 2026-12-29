"""Runnable Sequence example."""

from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv

from langchain.schema.runnable import RunnableSequence

# Load API keys and other settings from the environment file.
load_dotenv()

# Define the prompt template and its input variables.
prompt1 = PromptTemplate(
    template='Write a joke about {topic}',
    input_variables=['topic']
)

# Configure the language model used by this example.
model = ChatOpenAI()

# Configure the parser for structured model output.
parser = StrOutputParser()

# Define the prompt template and its input variables.
prompt2 = PromptTemplate(
    template='Explain the following joke - {text}',
    input_variables=['text']
)

# Build the LangChain runnable or processing chain.
chain = RunnableSequence(prompt1, model, parser, prompt2, model, parser)

# Execute the chain or model and display the result.
print(chain.invoke({'topic':'AI'}))
