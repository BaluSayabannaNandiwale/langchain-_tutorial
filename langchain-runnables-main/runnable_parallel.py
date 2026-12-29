"""Runnable Parallel example."""

from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv

from langchain.schema.runnable import RunnableSequence, RunnableParallel

# Load API keys and other settings from the environment file.
load_dotenv()

# Define the prompt template and its input variables.
prompt1 = PromptTemplate(
    template='Generate a tweet about {topic}',
    input_variables=['topic']
)

# Define the prompt template and its input variables.
prompt2 = PromptTemplate(
    template='Generate a Linkedin post about {topic}',
    input_variables=['topic']
)

# Configure the language model used by this example.
model = ChatOpenAI()

# Configure the parser for structured model output.
parser = StrOutputParser()

# Build the LangChain runnable or processing chain.
parallel_chain = RunnableParallel({

# Build the LangChain runnable or processing chain.
    'tweet': RunnableSequence(prompt1, model, parser),

# Build the LangChain runnable or processing chain.
    'linkedin': RunnableSequence(prompt2, model, parser)
})

# Execute the chain or model and display the result.
result = parallel_chain.invoke({'topic':'AI'})

print(result['tweet'])
print(result['linkedin'])
