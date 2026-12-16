from helpers import safe_request

lead = {
    "name": "John Doe",
    "email": "johndoe@gmail.com",
    "message": "I am interested in your services.",
    "budget": 1000
}

r = safe_request("POST", "https://snipping-ladies-karaoke.ngrok-free.dev/webhook", json=lead)

print(r.status_code)
print(r.json())