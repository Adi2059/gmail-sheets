# Gmail to Google Sheets Automation

## Project Description
This project automatically reads unread emails from a Gmail inbox and saves important email data into a Google Sheet using Python.

The script ensures that each email is processed only once by marking it as read after storing it in the sheet.

---

## How It Works
1. Connects to Gmail using Gmail API
2. Fetches unread emails from Inbox
3. Extracts sender, subject, date, and body
4. Appends the data into Google Sheets
5. Marks emails as read to avoid duplicates

---

## Technologies Used
- Python
- Gmail API
- Google Sheets API
- OAuth 2.0

---

## Setup Instructions


### Step 1: Clone the repository
```bash
git clone https://github.com/Adi2059/gmail-sheets.git
cd gmail-sheets
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt

