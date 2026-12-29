"""Runnable Branch example."""

from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv

from langchain.schema.runnable import RunnableSequence, RunnableParallel, RunnablePassthrough, RunnableBranch, RunnableLambda

# Load API keys and other settings from the environment file.
load_dotenv()

# Define the prompt template and its input variables.
prompt1 = PromptTemplate(
    template='Write a detailed report on {topic}',
    input_variables=['topic']
)

# Define the prompt template and its input variables.
prompt2 = PromptTemplate(
    template='Summarize the following text \n {text}',
    input_variables=['text']
)

# Configure the language model used by this example.
model = ChatOpenAI()

# Configure the parser for structured model output.
parser = StrOutputParser()

# Build the LangChain runnable or processing chain.
report_gen_chain = prompt1 | model | parser

# Build the LangChain runnable or processing chain.
branch_chain = RunnableBranch(
    (lambda x: len(x.split())>300, prompt2 | model | parser),

# Build the LangChain runnable or processing chain.
    RunnablePassthrough()
)

# Build the LangChain runnable or processing chain.
final_chain = RunnableSequence(report_gen_chain, branch_chain)

# Execute the chain or model and display the result.
print(final_chain.invoke({'topic':'Russia vs Ukraine'}))
