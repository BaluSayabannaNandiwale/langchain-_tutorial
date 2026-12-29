"""Prompt Template example."""

from langchain_core.prompts import PromptTemplate

from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

# Load API keys and other settings from the environment file.
load_dotenv()

# Configure the language model used by this example.
model = ChatOpenAI()

# detailed way

# Define the prompt template and its input variables.
template2 = PromptTemplate(
    template='Greet this person in 5 languages. The name of the person is {name}',
    input_variables=['name']
)

# fill the values of the placeholders

# Execute the chain or model and display the result.
prompt = template2.invoke({'name':'nitish'})

# Execute the chain or model and display the result.
result = model.invoke(prompt)

print(result.content)
