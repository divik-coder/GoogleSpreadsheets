from googleapiclient.discovery import build
from google.oauth2.service_account import Credentials


cred = Credentials.from_service_account_file(
    "credentials.json",
    scopes = {
        "https://www.googleapis.com/auth/spreadsheets",
        "https://www.googleapis.com/auth/drive"
    }
)

sheets_service = build("sheets","v4",credentials=cred).spreadsheets()

print(sheets_service)

response = sheets_service.create(body={
    "properties": {
        "title":"something intresting"
    }
}).execute()

