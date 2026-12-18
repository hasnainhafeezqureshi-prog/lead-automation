import gspread

gc = gspread.oauth(
    credentials_filename="credentials.json",
    authorized_user_filename="token.json"
)


def add_lead(name, email, message, budget, category, urgency, summary):
    sheet = gc.open("Leads").sheet1
    sheet.append_row([name, email, message, budget, category, urgency, summary])

if __name__ == "__main__":
    add_lead("My Test", "my_test@example.com", "My test lead", 1500, "website", "high", "Needs a clinic website")
    print("Lead Added")