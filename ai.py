from google import genai
from dotenv import load_dotenv
from typing import Literal
from pydantic import BaseModel
import os

load_dotenv()

client = genai.Client(api_key=os.getenv("GENAI_API_KEY"))

class LeadAnalalysis(BaseModel):
    category: Literal["website", "automation", "marketing", "other"]
    urgency: Literal["low", "medium", "high"]
    summary: str
    reply: str

def analyze_lead(name, message, budget):
    prompt = (
        f"A new lead named {name} wrote: '{message}'. Their budget is {budget}.\n Classify the lead, rate how urgent it is, write a one-sentence summary for the business owner, and write a short, polite reply email body addressed to the lead."
    ) 

    response = client.models.generate_content(
        model = "gemini-3.5-flash-lite",
        contents= prompt,
        config = {
            "response_mime_type": "application/json",
            "response_schema": LeadAnalalysis
        }
    )

    return response.parsed


if __name__ == "__main__":
    name = "John Doe"
    message = "I am interested in your services."
    budget = 1000

    analysis = analyze_lead(name, message, budget)
    print(analysis)