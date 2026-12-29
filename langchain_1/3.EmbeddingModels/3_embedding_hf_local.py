"""3 Embedding Hf Local example."""

from langchain_huggingface import HuggingFaceEmbeddings

# Configure the embeddings model.
embedding=HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

texts=[
    "The capital of India is New Delhi.",
    "The capital of France is Paris.",
    "The capital of Japan is Tokyo."
]

vector=embedding.embed_query(texts)

print(str(vector))
