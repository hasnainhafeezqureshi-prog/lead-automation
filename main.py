import requests
from helpers import safe_request

print("---------- Task 1 ----------")
url = "https://jsonplaceholder.typicode.com/users/1"
r = safe_request("GET", url)
print(f"Name: {r.json()['name']}")

print()
print("---------- Task 2 ----------")
payload = {"title": "Test lead", "body": "Needs a website", "budget": 1000, "userId": 1}
r = safe_request("POST", "https://jsonplaceholder.typicode.com/posts", json=payload)
print(f"Status Code: {r.status_code}")

print()
print("---------- Task 3 ----------")
url = "https://jsonplaceholder.typicode.com/posts/99999"
try:
    r = safe_request("GET", url)
    print(f"Name: {r.json()['name']}")
except requests.exceptions.HTTPError as e:
    print(f"HTTP Error: {e}")