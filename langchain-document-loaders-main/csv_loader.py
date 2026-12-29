"""Csv Loader example."""

from langchain_community.document_loaders import CSVLoader

# Configure the loader or text splitter.
loader = CSVLoader(file_path='Social_Network_Ads.csv')

docs = loader.load()

print(len(docs))
print(docs[1])
