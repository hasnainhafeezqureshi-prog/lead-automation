from fastapi import FastAPI
from pydantic import BaseModel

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
    return {"status": "received", "name": lead.name}