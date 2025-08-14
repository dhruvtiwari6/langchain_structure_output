from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from typing import TypedDict

load_dotenv()

llm = ChatGoogleGenerativeAI(
    model = "gemini-2.5-flash"
)

#schema
class Review(TypedDict):
    summary: str
    sentiment: str

structure_model = llm.with_structured_output(Review)
result = structure_model.invoke(" I usually don't comment on videos, but after following this series, I have to say it's absolutely amazing. Everything you're teaching is crystal clear. If I had the money, I'd give you a Super Thanks — but still, thank you, bro")

print(result)



