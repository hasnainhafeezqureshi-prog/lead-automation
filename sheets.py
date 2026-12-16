import gspread

gc = gspread.oauth(
    credentials_filename="credentials.json",
    authorized_user_filename="token.json"
)

sheet = gc.open("Leads").sheet1
print(sheet.get_all_values())