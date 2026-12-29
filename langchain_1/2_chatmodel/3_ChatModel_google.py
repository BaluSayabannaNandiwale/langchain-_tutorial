"""3 Chatmodel Google example."""

from lanchain_google import ChatGoogle
from dotenv import load_dotenv

# Load API keys and other settings from the environment file.
load_dotenv()

model=ChatGoogle(model='gpt-2',temperature=1.5,max_completion_token=10)

# Execute the chain or model and display the result.
result=model.invoke("what is the capital of india?")

print(result)
