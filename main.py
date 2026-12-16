from fastapi import FastAPI
from pydantic import BaseModel
from sheets import add_lead
from ai import analyze_lead

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Welcome to the FastAPI application!"}

@app.get("/health")
def health():
    return {"status": "ok"}


class Lead(BaseModel):
    name: str
    email: str
    message: str
    budget: int = 0

@app.post("/webhook")
def receive_lead(lead: Lead):
    print(lead)
    analysis = analyze_lead(lead.name, lead.message, lead.budget)
    add_lead(lead.name, lead.email, lead.message, lead.budget, analysis.category, analysis.urgency, analysis.summary)
    return {"status": "received", "name": lead.name}