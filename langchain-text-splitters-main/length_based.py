"""Length Based example."""

from langchain.text_splitter import CharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader

# Configure the loader or text splitter.
loader = PyPDFLoader('dl-curriculum.pdf')

docs = loader.load()

# Configure the loader or text splitter.
splitter = CharacterTextSplitter(
    chunk_size=200,
    chunk_overlap=0,
    separator=''
)

result = splitter.split_documents(docs)

print(result[1].page_content)
