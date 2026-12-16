from helpers import safe_request

lead = {
    "name": "Hasan",
    "email": "hasan@gmail.com",
    "message": "I want you to automate lead follow ups for me ASAP.",
    "budget": 10000
}

r = safe_request("POST", "https://snipping-ladies-karaoke.ngrok-free.dev/webhook", json=lead)

print(r.status_code)
print(r.json())