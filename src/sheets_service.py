import os
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build

SCOPES = [
    "https://www.googleapis.com/auth/spreadsheets"
]

SPREADSHEET_ID = "1wthoM-YtKCrFz7vgQnZtWFTlLteyE6E4WHEmgr8nFJE"
RANGE_NAME = "Sheet1!A:D"

def get_sheets_service():
    creds = None

    if os.path.exists("token.json"):
        creds = Credentials.from_authorized_user_file("token.json", SCOPES)

    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            raise Exception("Token not found or invalid. Run Gmail auth first.")

    service = build("sheets", "v4", credentials=creds)
    return service


def append_row(values):
    service = get_sheets_service()
    sheet = service.spreadsheets()

    body = {
        "values": [values]
    }

    sheet.values().append(
        spreadsheetId=SPREADSHEET_ID,
        range=RANGE_NAME,
        valueInputOption="RAW",
        body=body
    ).execute()
