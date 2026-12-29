"""Pdf Loader example."""

from langchain_community.document_loaders import PyPDFLoader

# Configure the loader or text splitter.
loader = PyPDFLoader('dl-curriculum.pdf')

docs = loader.load()

print(len(docs))

print(docs[0].page_content)
print(docs[1].metadata)
