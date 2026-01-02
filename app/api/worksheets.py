from typing import Any, Dict, List
from fastapi import APIRouter, Body, Depends, Path, Query


from app.utils import handle_functions
from app.services.google_sheets import GoogleSheetService
from app.dependencies.sheets import get_google_sheet_service



router = APIRouter(prefix="/api",tags=["worksheets"])


@router.get("/{spreadsheet_id}/worksheets")
@handle_functions
def get_worksheets(spreadsheet_id: str = Path(..., description="ID of the Google spreadsheet"),service:GoogleSheetService = Depends(get_google_sheet_service)):
    names = service.get_worksheets_name(spreadsheet_id)
    return {"worksheets": names}

@router.get("/{spreadsheet_id}/{worksheet_name}")
@handle_functions
def get_worksheet_by_name(spreadsheet_id: str = Path(..., description="ID of the Google spreadsheet"),worksheet_name:str = Path(...,description="Name of the worksheet"),service:GoogleSheetService = Depends(get_google_sheet_service)):
    worksheet_object = service.get_worksheet_by_name(spreadsheet_id,worksheet_name)
    return {"worksheet": worksheet_object}

@router.put("/{spreadsheet_id}/{worksheet_name}/rename")
@handle_functions
def rename_worksheet(spreadsheet_id: str = Path(..., description="ID of the Google spreadsheet"),worksheet_name:str = Path(...,description="Name of the worksheet"),new_name: str = Query(..., description="New name of the sheet"),service:GoogleSheetService = Depends(get_google_sheet_service)):
    
    result = service.rename_worksheet(spreadsheet_id,worksheet_name,new_name)
    return {"worksheet": {f"Worksheet renamed to new name {new_name}"}}


@router.get("/{spreadsheet_id}/{worksheet_name}/read")
@handle_functions
def read_worksheet(spreadsheet_id: str = Path(..., description="ID of the Google spreadsheet"),worksheet_name:str = Path(...,description="Name of the worksheet"),service:GoogleSheetService = Depends(get_google_sheet_service)):
    
    data = service.read_worksheet(spreadsheet_id,worksheet_name)
    return data



@router.put("/{spreadsheet_id}/{worksheet_name}/write")
@handle_functions
def write_to_worksheet(
    spreadsheet_id: str = Path(..., description="ID of the Google spreadsheet"),
    worksheet_name:str = Path(...,description="Name of the worksheet"),
    data: List[Dict[str,Any]] = Body(...,description="the data to write to the worksheet"),
    start_cell:str = Query("A1",description="The cell where the data insertion should start"), 
    service:GoogleSheetService = Depends(get_google_sheet_service)):
        
    service.write_to_worksheet(spreadsheet_id,worksheet_name,data,start_cell)

    return {"message":"Data inserted successfully"}


@router.put("/{spreadsheet_id}/{worksheet_name}/append")
@handle_functions
def append_records_to_worksheet(
    
    spreadsheet_id: str = Path(..., description="ID of the Google spreadsheet"),
    worksheet_name:str = Path(...,description="Name of the worksheet"),
    records: List[Dict[str,Any]] = Body(...,description="the record to append the worksheet"),
    start_cell:str = Query("A1",description="The cell where the data insertion should start"), 
    service:GoogleSheetService = Depends(get_google_sheet_service)):
        
    service.write_to_worksheet(spreadsheet_id,worksheet_name,records,start_cell)

    return {"message":"Data inserted successfully"}

















