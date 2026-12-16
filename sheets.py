import gspread

gc = gspread.oauth(
    credentials_filename="credentials.json",
    authorized_user_filename="token.json"
)

sheet = gc.open("Leads").sheet1

def add_lead(name, email, message, budget):
    sheet.append_row([name, email, message, budget])

if __name__ == "__main__":
    add_lead("My Test", "my_test@example.com", "My test lead", 1500)
    print("Lead Added")