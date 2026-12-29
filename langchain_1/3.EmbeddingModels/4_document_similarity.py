"""4 Document Similarity example."""

from langchain_openai import OpenAIEmdeddings
from dotenv import load_dotenv
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

# Load API keys and other settings from the environment file.
load_dotenv()

# Configure the embeddings model.
embedding=OpenAIEmbeddings(model="text-embedding-3-large",dimensions=1536,chunk_size=1000,openai_api_key="sk-proj-wvm_rBzWDxpSt94FyM3fbUveRah3HEYR2tSm3ZwCdNfBpb_eflMuO_ol1bn")

documents=[
    "The capital of India is New Delhi.",
    "The capital of France is Paris.",
]

query="what is the capital of india?"

doc_embeddings=embedding.embed_documents(documents)
query_embedding=embedding.embed_query(query)

consine_similarities=cosine_similarity([query_embedding],doc_embeddings)


print(list(enumerate(consine_similarities[0]))[-1])
