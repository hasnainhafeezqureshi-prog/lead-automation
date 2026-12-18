from fastapi import FastAPI
from pydantic import BaseModel
from sheets import add_lead
from ai import analyze_lead, LeadAnalysis
from email_sender import send_reply
import logging

import logging
logging.basicConfig(
    filename="app.log",
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
)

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
    logging.info(f"Lead received: {lead.email}")
    print(lead)
    try:
        analysis = analyze_lead(lead.name, lead.message, lead.budget)
    except Exception as e:
        logging.error(f"AI failed for {lead.email}: {e}")
        analysis = LeadAnalysis(
        category="other",
        urgency="medium",
        summary="AI unavailable",
        reply="Thanks for reaching out. We'll get back to you soon.",
    )
    try:
        add_lead(lead.name, lead.email, lead.message, lead.budget, analysis.category, analysis.urgency, analysis.summary)
    except Exception as e:
        logging.error(f"Sheet failed for {lead.email}: {e}")
        with open("backup_leads.txt", "a") as f:
            f.write(f"{lead}\n")

    try:
        send_reply(lead.email, "Thanks for reaching out", analysis.reply)
    except Exception as e:
        logging.error(f"Email failed for {lead.email}: {e}")
    
    return {"status": "received", "name": lead.name}