"""Runnable Lambda example."""

from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv

from langchain.schema.runnable import RunnableSequence, RunnableLambda, RunnablePassthrough, RunnableParallel

# Load API keys and other settings from the environment file.
load_dotenv()

def word_count(text):
    return len(text.split())

# Define the prompt template and its input variables.
prompt = PromptTemplate(
    template='Write a joke about {topic}',
    input_variables=['topic']
)

# Configure the language model used by this example.
model = ChatOpenAI()

# Configure the parser for structured model output.
parser = StrOutputParser()

# Build the LangChain runnable or processing chain.
joke_gen_chain = RunnableSequence(prompt, model, parser)

# Build the LangChain runnable or processing chain.
parallel_chain = RunnableParallel({

# Build the LangChain runnable or processing chain.
    'joke': RunnablePassthrough(),

# Build the LangChain runnable or processing chain.
    'word_count': RunnableLambda(word_count)
})

# Build the LangChain runnable or processing chain.
final_chain = RunnableSequence(joke_gen_chain, parallel_chain)

# Execute the chain or model and display the result.
result = final_chain.invoke({'topic':'AI'})

final_result = """{} \n word count - {}""".format(result['joke'], result['word_count'])

print(final_result)
