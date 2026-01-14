import os
import pickle
import base64
from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request
from googleapiclient.discovery import build

# ================= CONFIG =================
SCOPES = [
    "https://www.googleapis.com/auth/gmail.modify",
    "https://www.googleapis.com/auth/spreadsheets"
]

SPREADSHEET_ID = "1Cep3bgBXxWMa06AZ2RjmXEQwJ9Q3zhcSQ1KIFVBwDMw"
RANGE_NAME = "Sheet1!A:D"

MAX_BODY_CHARS = 2000   # 🔐 Google Sheets safety limit

# ================= AUTH =================
def get_credentials():
    creds = None

    if os.path.exists("token.pickle"):
        with open("token.pickle", "rb") as token:
            creds = pickle.load(token)

    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(
                "credentials/credentials.json", SCOPES
            )
            creds = flow.run_local_server(port=0)

        with open("token.pickle", "wb") as token:
            pickle.dump(creds, token)

    return creds

# ================= SERVICES =================
def get_gmail_service():
    return build("gmail", "v1", credentials=get_credentials())

def get_sheets_service():
    return build("sheets", "v4", credentials=get_credentials())

# ================= EMAIL PARSER =================
def parse_email(message):
    headers = message["payload"]["headers"]
    header_dict = {h["name"]: h["value"] for h in headers}

    sender = header_dict.get("From", "")[:200]
    subject = header_dict.get("Subject", "")[:200]
    date = header_dict.get("Date", "")[:100]

    body = ""
    payload = message["payload"]

    if "parts" in payload:
        for part in payload["parts"]:
            if part["mimeType"] == "text/plain" and "data" in part["body"]:
                body = base64.urlsafe_b64decode(
                    part["body"]["data"]
                ).decode("utf-8", errors="ignore")
                break
    else:
        if "data" in payload["body"]:
            body = base64.urlsafe_b64decode(
                payload["body"]["data"]
            ).decode("utf-8", errors="ignore")

    body = body[:MAX_BODY_CHARS]   # ✅ IMPORTANT FIX

    return [sender, subject, date, body]

# ================= SHEETS APPEND =================
def append_to_sheet(rows):
    sheets_service = get_sheets_service()

    body = {"values": rows}

    sheets_service.spreadsheets().values().append(
        spreadsheetId=SPREADSHEET_ID,
        range=RANGE_NAME,
        valueInputOption="RAW",
        body=body
    ).execute()

# ================= MAIN =================
def main():
    gmail_service = get_gmail_service()
 
    results = gmail_service.users().messages().list(
        userId="me",
        labelIds=["INBOX", "UNREAD"]
    ).execute()

    messages = results.get("messages", [])

    if not messages:
        print("No new unread emails found.")
        return

    rows = []

    for msg in messages:
        message = gmail_service.users().messages().get(
            userId="me",
            id=msg["id"]
        ).execute()

        rows.append(parse_email(message))

        # Mark email as READ
        gmail_service.users().messages().modify(
            userId="me",
            id=msg["id"],
            body={"removeLabelIds": ["UNREAD"]}
        ).execute()

    append_to_sheet(rows)
    print(f"{len(rows)} emails added to Google Sheet.")

# ================= RUN =================
if __name__ == "__main__":
    main()
