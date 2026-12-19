from helpers import safe_request
import requests

URL = "http://127.0.0.1:8000/webhook"
EMAIL = "hasnainhafeezqureshi@gmail.com"

lead = {
    "name": "Hasan",
    "email": EMAIL,
    "message": "I need a website for my dental clinic by next week.",
    "budget": 1000
}

try:
    r = safe_request("POST", URL, json=lead, timeout=60)
    print(r.status_code, r.json())
except requests.exceptions.HTTPError as e:
    print("Rejected:", e)


