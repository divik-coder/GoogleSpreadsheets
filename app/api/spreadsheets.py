from fastapi import APIRouter, Depends, Path,Body


from app.dependencies.sheets import get_google_sheet_service
from app.services.google_sheets import GoogleSheetService
from app.models.base import CreateSheetRequest, RenameSheetRequest
from app.utils import handle_functions

router = APIRouter(prefix="/api",tags=["spreadsheets"])


@router.post("/spreadsheets/create")
@handle_functions
def google_spreadsheets_create(request: CreateSheetRequest,service:GoogleSheetService = Depends(get_google_sheet_service)):    
    spreadsheet_id, spreadsheet_url  = service.create_spreadsheet(request.spreadsheet_name,request.spreadsheet_title)
    return {"Spreadsheet_Id":spreadsheet_id,"Spreadsheet_url":spreadsheet_url}



@router.put("/spreadsheets/{spreadsheet_id}/rename")
@handle_functions
def spreadsheet_rename(request: RenameSheetRequest= Body(...,description="The new name for the spreadsheet"),spreadsheet_id: str = Path(..., description="ID of the Google spreadsheet"),service:GoogleSheetService = Depends(get_google_sheet_service)):
   result = service.rename_spreadsheet(spreadsheet_id,request.new_name)
   return {"result":result}


@router.delete("/spreadsheets/{spreadsheet_id}")
@handle_functions
def spreadsheet_delete(spreadsheet_id: str = Path(..., description="ID of the Google spreadsheet"),service:GoogleSheetService = Depends(get_google_sheet_service)):
    service.delete_spreadsheet(spreadsheet_id)
    return {"message":"Spreadsheet deleted successfully"}


