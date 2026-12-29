"""Message Placeholder example."""

from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
# chat template

# Define the prompt template and its input variables.
chat_template = ChatPromptTemplate([
    ('system','You are a helpful customer support agent'),
    MessagesPlaceholder(variable_name='chat_history'),
    ('human','{query}')
])

chat_history = []
# load chat history
with open('chat_history.txt') as f:
    chat_history.extend(f.readlines())

print(chat_history)

# create prompt

# Execute the chain or model and display the result.
prompt = chat_template.invoke({'chat_history':chat_history, 'query':'Where is my refund'})

print(prompt)
