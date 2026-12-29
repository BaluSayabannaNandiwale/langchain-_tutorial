"""Temperature example."""

from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

# Load API keys and other settings from the environment file.
load_dotenv()

# Configure the language model used by this example.
model = ChatOpenAI(model='gpt-4', temperature=1.5)

# Execute the chain or model and display the result.
result = model.invoke("Write a 5 line poem on cricket")

print(result.content)
