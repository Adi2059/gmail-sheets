+----------------+
|     User       |
+----------------+
        |
        | OAuth 2.0 Consent
        v
+----------------+
| Google OAuth   |
| Authorization  |
+----------------+
        |
        | Access Token
        v
+----------------+        Read Emails        +--------------------+
|   Python App   | -----------------------> |     Gmail API      |
|   (main.py)    |                          +--------------------+
        |
        | Write Rows
        v
+--------------------+
| Google Sheets API |
+--------------------+
        |
        v
+--------------------+
| Google Sheet File |
+--------------------+







# Gmail to Google Sheets Automation

## Project Description
This project automates the process of reading emails from Gmail and logging relevant information into a Google Sheet.
It is built using Python, Gmail API, and Google Sheets API, with OAuth 2.0 authentication.

The solution is designed to:

Securely access Gmail using OAuth

Avoid duplicate email entries

Persist state across multiple runs

Be simple to set up and extend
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

### Step 2: Create Virtual Environment (Recommended)
```bash

pip install -r requirements.txt

4️⃣ Google Cloud Setup

Go to Google Cloud Console

Create a new project

Enable:

Gmail API

Google Sheets API

Configure OAuth Consent Screen

Create OAuth Client ID

Download credentials.json

5️⃣ Configure Project

Place credentials.json in the root folder

Update spreadsheet ID and configuration in config.py
