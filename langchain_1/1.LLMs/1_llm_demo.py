"""1 Llm Demo example."""

from dotenv import load_dotenv

from langchain_openai import ChatOpenAI

load_dotenv(override=True)

# Configure the language model used by this example.
llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.7)

# Execute the chain or model and display the result.
result = llm.invoke("What is the capital of France?")

print(result.content)
