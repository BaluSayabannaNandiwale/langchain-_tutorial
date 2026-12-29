"""5 Chatmodel Hf Local example."""

from langchain_huggingface import ChatHuggingFace,HuggingFacePipeline
from dotenv import load_dotenv

# Load API keys and other settings from the environment file.
load_dotenv()

os.environ["HUGGINGFACEHUB_API_TOKEN"]="hf

# Configure the language model used by this example.
llm=HuggingFacePipeline(
    model="google/flan-t5-xxl",
    task="text2text-generation",
    pipeline_kwargs=(   
        temperature=1.5,
        max_length=10
    )
    )

model=ChatHuggingFace(llm=llm,)

# Execute the chain or model and display the result.
result=model.invoke("what is the capital of india?")

print(result.content)
