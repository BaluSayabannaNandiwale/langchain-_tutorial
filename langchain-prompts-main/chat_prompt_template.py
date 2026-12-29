"""Chat Prompt Template example."""

from langchain_core.prompts import ChatPromptTemplate

# Define the prompt template and its input variables.
chat_template = ChatPromptTemplate([
    ('system', 'You are a helpful {domain} expert'),
    ('human', 'Explain in simple terms, what is {topic}')
])

# Execute the chain or model and display the result.
prompt = chat_template.invoke({'domain':'cricket','topic':'Dusra'})

print(prompt)
