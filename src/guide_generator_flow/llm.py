import os
from crewai import LLM
from dotenv import load_dotenv

load_dotenv()

llm = LLM(
    model=os.getenv("MODEL"),
    api_key=os.getenv("OPENAI_API_KEY"),
)