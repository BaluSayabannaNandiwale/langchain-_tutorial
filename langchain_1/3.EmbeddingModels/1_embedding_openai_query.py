"""1 Embedding Openai Query example."""

from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv

# Load API keys and other settings from the environment file.
load_dotenv()

# Configure the embeddings model.
OpenAIEmbeddings(model="text-embedding-3-large",dimensions=1536,chunk_size=1000,openai_api_key="sk-proj-wvm_rBzWDxpSt94FyM3fbUveRah3HEYR2tSm3ZwCdNfBpb_eflMuO_ol1bn")

result=embedding.embed_query("what is the capital of india?")

print(str(result))
