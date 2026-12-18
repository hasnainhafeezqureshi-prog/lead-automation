from helpers import safe_request
import requests

URL = "http://127.0.0.1:8000/webhook"
EMAIL = "hasnainhafeezqureshi@gmail.com"

leads = [
    {"name": "Sara Ahmed", "email": EMAIL, "message": "I need a website by Friday for my clinic", "budget": 2000},
    {"name": "Bilal", "email": EMAIL, "message": "hello", "budget": 0},
    {"name": "Hira Khan", "email": EMAIL, "message": "Can you automate my WhatsApp replies?"},
    {"email": EMAIL, "message": "Missing name test", "budget": 100}
]

for lead in leads:
    try:
        r = safe_request("POST", URL, json=lead)
        print(r.status_code, r.json())
    except requests.exceptions.HTTPError as e:
        print("Rejected:", e)
        