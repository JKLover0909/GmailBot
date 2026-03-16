import os
import time
import base64
import pickle
import requests

from dotenv import load_dotenv

from googleapiclient.discovery import build # type: ignore
from google_auth_oauthlib.flow import InstalledAppFlow # type: ignore

from openai import OpenAI # type: ignore


# ==========================
# Load ENV
# ==========================

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
TELEGRAM_CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")
GMAIL_CREDENTIALS_PATH = os.getenv("GMAIL_CREDENTIALS_PATH")

client = OpenAI(api_key=OPENAI_API_KEY)

SCOPES = ["https://www.googleapis.com/auth/gmail.modify"]


# ==========================
# Gmail Auth
# ==========================

def gmail_auth():

    creds = None

    if os.path.exists("token.pkl"):
        with open("token.pkl", "rb") as token:
            creds = pickle.load(token)

    if not creds or not creds.valid:

        flow = InstalledAppFlow.from_client_secrets_file(
            GMAIL_CREDENTIALS_PATH,
            SCOPES
        )

        creds = flow.run_local_server(port=0)

        with open("token.pkl", "wb") as token:
            pickle.dump(creds, token)

    service = build("gmail", "v1", credentials=creds)

    return service


# ==========================
# Telegram
# ==========================

def send_telegram(message):

    url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage"

    payload = {
        "chat_id": TELEGRAM_CHAT_ID,
        "text": message,
        "parse_mode": "Markdown"
    }

    requests.post(url, json=payload)


# ==========================
# OpenAI summary
# ==========================

def summarize_email(text):

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {
                "role": "system",
                "content": "Summarize the email in 3 concise bullet points."
            },
            {
                "role": "user",
                "content": text
            }
        ]
    )

    return response.choices[0].message.content


# ==========================
# Extract body
# ==========================

def get_email_body(payload):

    if "parts" in payload:

        for part in payload["parts"]:

            if part["mimeType"] == "text/plain":

                data = part["body"]["data"]

                return base64.urlsafe_b64decode(data).decode()

    if "body" in payload and "data" in payload["body"]:

        data = payload["body"]["data"]

        return base64.urlsafe_b64decode(data).decode()

    return ""


# ==========================
# Process Emails
# ==========================

def process_emails(service):

    results = service.users().messages().list(
        userId="me",
        q="is:unread",
        maxResults=5
    ).execute()

    messages = results.get("messages", [])

    if not messages:
        return

    for msg in messages:

        msg_data = service.users().messages().get(
            userId="me",
            id=msg["id"]
        ).execute()

        payload = msg_data["payload"]

        subject = ""
        sender = ""

        for h in payload["headers"]:

            if h["name"] == "Subject":
                subject = h["value"]

            if h["name"] == "From":
                sender = h["value"]

        body = get_email_body(payload)

        if not body:
            continue

        summary = summarize_email(body[:4000])

        telegram_message = f"""
📧 *New Email*

*From:* {sender}

*Subject:* {subject}

🤖 *Summary*

{summary}
"""

        send_telegram(telegram_message)

        print("Processed:", subject)

        # Mark email as read
        service.users().messages().modify(
            userId="me",
            id=msg["id"],
            body={"removeLabelIds": ["UNREAD"]}
        ).execute()


# ==========================
# Main Loop
# ==========================

def main():

    print("🚀 Gmail AI bot started")

    service = gmail_auth()

    while True:

        try:

            process_emails(service)

        except Exception as e:

            print("Error:", e)

        time.sleep(15)


if __name__ == "__main__":
    main()