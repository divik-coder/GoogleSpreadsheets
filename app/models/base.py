from pydantic import BaseModel



class CreateSheetRequest(BaseModel):
    spreadsheet_name: str = "Untitled"
    spreadsheet_title: str = "first"



class RenameSheetRequest(BaseModel):
    new_name: str
    
    