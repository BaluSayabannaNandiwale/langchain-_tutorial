"""Directory Loader example."""

from langchain_community.document_loaders import DirectoryLoader, PyPDFLoader

# Configure the loader or text splitter.
loader = DirectoryLoader(
    path='books',
    glob='*.pdf',
    loader_cls=PyPDFLoader
)

docs = loader.lazy_load()

for document in docs:
    print(document.metadata)
