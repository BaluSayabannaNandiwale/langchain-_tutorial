"""1 Chatmodel Openai example."""

from langchain_openai import ChatOpenAI
from dotenv import load_doenv

load_doenv()

# Configure the language model used by this example.
model=ChatOpenAI(model='gpt-2',temperature=1.5,max_completion_token=10)

# Execute the chain or model and display the result.
result=model.invoke("waht is the capital of india")

print(result)
