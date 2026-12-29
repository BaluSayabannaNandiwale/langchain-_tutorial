"""Parallel Chain example."""

from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

from langchain_anthropic import ChatAnthropic

from langchain_schema.runnable import RunnableParallel

# Load API keys and other settings from the environment file.
load_dotenv()

# Configure the language model used by this example.
model=ChatOpenAI()

# Configure the language model used by this example.
model2=ChatAnthropic(model_name='claude-3')

# Define the prompt template and its input variables.
prompt1=PromptTemplate(
    template='generate a detailed report om {topic}',
    input_variables=['topic']
)

# Define the prompt template and its input variables.
prompt2=PromptTemplate(
    template='generate a 5 pinter from the following text \n {text}',
    input_variables=['text']
)

# Define the prompt template and its input variables.
prompt3=PromptTemplate(
    template='generate a 5 pinter from the following text \n {text}',
    input_variables=['notes','quiz']
)


# Configure the parser for structured model output.
parser=StrOutputParser()

# Build the LangChain runnable or processing chain.
parallel_chain=RunnableParallel({
    'notes':prompt1|model1|parser,
    'quiz':prompt2|model2|parser
})

# Build the LangChain runnable or processing chain.
marge_chain=prompt3|model1|parser

# Build the LangChain runnable or processing chain.
chain=parallel_chain|marge_chain

text="""
"""

# Execute the chain or model and display the result.
result=chain.invoke({'text':text})
print(result)
