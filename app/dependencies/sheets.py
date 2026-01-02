from google.oauth2.service_account import Credentials
from app.services.google_sheets import GoogleSheetService

cred = Credentials.from_service_account_file(
    "app/credentials/credentials.json",
    scopes = {
        "https://www.googleapis.com/auth/spreadsheets",
        "https://www.googleapis.com/auth/drive"
    }
)

sheets_service = GoogleSheetService(cred)


def get_google_sheet_service():
    return sheets_service
