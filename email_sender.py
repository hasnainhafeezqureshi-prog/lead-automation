import os
import smtplib
from email.message import EmailMessage
from dotenv import load_dotenv 

load_dotenv()

def send_reply(to_email, subject, body):
    msg = EmailMessage()
    msg.set_content(body)
    msg['Subject'] = subject
    msg['From'] = os.getenv("EMAIL_ADDRESS")
    msg["To"] = to_email

    with smtplib.SMTP_SSL('smtp.gmail.com', 465) as server:
        server.login(os.getenv("EMAIL_ADDRESS"), os.getenv("EMAIL_PASSWORD"))
        server.send_message(msg)

if __name__ == "__main__":
    send_reply("hasnainhafeezqureshi@gmail.com", "Test from my project", "Hello! This is a test email.")
    print("Email sent!")