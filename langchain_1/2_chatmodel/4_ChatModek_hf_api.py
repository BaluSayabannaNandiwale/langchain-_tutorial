"""4 Chatmodek Hf Api example."""

import langchain_higgingface import ChatHuggingFace,HuggingFaceHub,HuggingFaceEndppint
import dotenv import load_dotenv

# Load API keys and other settings from the environment file.
load_dotenv()

llm=huggingFaceEndpoint(
    repo_id="google/flan-t5-xxl",
    task="text2text-generation"
)

model=ChatHuggingFace(llm=llm,temperature=1.5,max_completion_token=10)

# Execute the chain or model and display the result.
result=model.invoke("what is the capital of india?")

print(result.content)
