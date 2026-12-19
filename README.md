# AI Lead Handler

Automatically sorts, saves and answers website leads within seconds.

## The problem
Small businesses reply to enquiries too slowly and lose customers. Also, for known and busy realtors, it becomes hard to keep record of who was contacted and who not and what clients are in pending. This app automatically captures the data from the filling source (form/website/etc) and writes it in excel file. Also, it sends a follow up email so that a customer is not lost.

## What it does
1. A form sends a lead (name, email, message, budget) to a webhook
2. Gemini classifies it: category, urgency, one-line summary and a draft reply
3. The lead is saved as a row in Google Sheets
4. The reply is emailed to the customer through the Gmail API
5. If any step fails, the lead is not lost (backup file + log)

## Tech stack
Python, FastAPI, Pydantic, Gemini API, Google Sheets API (OAuth), Gmail API (OAuth), ngrok for testing.

## Project files
| File | Job |
|---|---|
| `main.py` | FastAPI server with the `/webhook` endpoint |
| `ai.py` | Gemini lead analysis with a validated output shape |
| `sheets.py` | Saves leads to Google Sheets |
| `email_sender.py` | Sends the reply through the Gmail API |
| `helpers.py` | `safe_request`: retries on server errors, fails fast on client errors |
| `test_webhook.py` | Sends sample leads to the webhook |

## Setup
1. Clone the repo and create a virtual environment:
   `python -m venv .venv`, then activate it
2. `pip install -r requirements.txt`
3. Copy `.env.example` to `.env` and add your Gemini API key
4. In Google Cloud, enable the Sheets, Drive and Gmail APIs, create a Desktop OAuth client, and save it as `credentials.json`
5. Create a Google Sheet named `Leads` with headers: Name, Email, Message, Budget, Category, Urgency, Summary
6. Run `python sheets.py` and `python email_sender.py` once to approve access
7. Start the server: `uvicorn main:app --reload`
8. In another terminal: `python test_webhook.py`

## Error handling
- AI fails: the lead is still saved and gets a plain reply
- Sheet fails: the lead goes to `backup_leads.txt`
- Email fails: the failure is logged, and the lead stays saved
- Everything is recorded in `app.log`

## Known limitations
- slow replies (over 10 seconds) can cause a retry and a duplicate lead
- Google tokens expire after 7 days while the app is in Testing mode
- runs locally, so production use needs hosting

## Demo
[Video link, added in the next step]

## Author
Hasnain Qureshi, https://linktr.ee/hasnainhafeezqureshi