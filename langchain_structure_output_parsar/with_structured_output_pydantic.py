"""With Structured Output Pydantic example."""

from langchain_openai import OpenAI,ChatOpenAI
from dotenv import load_dotenv
from typing import TypedDict,Annotated,Optional

# Load API keys and other settings from the environment file.
load_dotenv()

# Configure the language model used by this example.
model=ChatOpenAI()

#schema
class Review(TypedDict):
    key_themes:Annotated[list[str],""]
    summary:Annotated[str,""]
    sentiment:Annotated[str,""]
    pros:Annotated[Optional[list[str]],""]
    cons:Annotated[Optiaonal,[list[str]],""]
    name:Annotated[Optional[str],""]

structured_model=model.with_structured_output(Review)

# Execute the chain or model and display the result.
result=structured_model.invoke("""the hardaware is greate ,but the softwarer feels bloated.
there are too  many pre-installed apps i can't remove.also,
the ui look outdated compared to other brands. hoping fro a software update to fix this""")

print(result)
print(result['summary'])
print(result['sentiment'])
