"""Runnable Passthrough example."""

from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv

from langchain.schema.runnable import RunnableSequence, RunnableParallel, RunnablePassthrough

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
joke_gen_chain = RunnableSequence(prompt1, model, parser)

# Build the LangChain runnable or processing chain.
parallel_chain = RunnableParallel({

# Build the LangChain runnable or processing chain.
    'joke': RunnablePassthrough(),

# Build the LangChain runnable or processing chain.
    'explanation': RunnableSequence(prompt2, model, parser)
})

# Build the LangChain runnable or processing chain.
final_chain = RunnableSequence(joke_gen_chain, parallel_chain)

# Execute the chain or model and display the result.
print(final_chain.invoke({'topic':'cricket'}))
