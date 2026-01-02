
from fastapi import HTTPException
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
from httpx import HTTPError
from typing import Any, Dict, List





class GoogleSheetService:
  
    def __init__(self,cred):
        self.sheet_service = build("sheets","v4",credentials=cred).spreadsheets()
        self.drive_service = build("drive","v3",credentials=cred)
        
    def create_spreadsheet(self,spreadsheet_name: str,spreadsheet_title:str):
        
        body = {
            "properties": {"title":spreadsheet_name},
            "sheets": [{
                "properties": {"title":spreadsheet_title}
            }]  
        }
        
        response = self.sheet_service.create(body=body).execute()
        
        spreadsheet_id= response["spreadsheetId"]
        spreadsheet_sharelink = response["spreadsheetUrl"]
        
        
        permisson = {
            "role":"writer",
            "type": "user",
            "emailAddress": "geo.svk.rqp@gmail.com"
        }
        
        self.drive.permissions().create(
            fileId = spreadsheet_id,
            body= permisson
        ).execute()
            
        return spreadsheet_id,spreadsheet_sharelink
        
    def rename_spreadsheet(self,spreadsheet_id: str,new_name: str):
     
        request_body = {
        "requests": [
                {
                    "updateSpreadsheetProperties": {
                        "properties": {"title": new_name},
                        "fields": "title",
                    }
                }
            ]
        }

        result = self.sheets_service.batchUpdate(
            spreadsheetId=spreadsheet_id, body=request_body
        ).execute()

        return result
    
    def delete_spreadsheet(self,spreadsheet_id: str):
        self.drive_service.files().delete(fileId=spreadsheet_id).execute()

    def get_worksheets_name(self,spreadsheet_id: str)-> List[str]:
        metadata = self.sheet_service.get(spreadsheetId=spreadsheet_id).execute()
        whorksheets = metadata.get("sheets",[])
        worksheets_names = [sheet["properties"]["title"] for sheet in whorksheets]
        return worksheets_names
    
    def get_worksheet_by_name(self,spreadsheet_id: str,worksheet_name: str):
        metadata = self.sheet_service.get(spreadsheetId=spreadsheet_id).execute()
        whorksheets = metadata.get("sheets",[])
        worksheet = next(
            (
                sheet
                for sheet in whorksheets
                if sheet["properties"]["title"] == worksheet_name
            ),
            None
        )
        
        if worksheet is None:
            raise HTTPException(status_code=404,detail=f"Worksheet {worksheet_name} not found")
        
        return worksheet
        
    
    def rename_worksheet(self,spreadsheet_id:str,worksheet_name:str,new_name:str):
        worksheet = self.get_worksheet_by_name(spreadsheet_id,worksheet_name)
        
        sheet_id = worksheet["properties"]["sheetId"]
        
        request_body = {
            
            "requests":[
                {
                    "updateSheetProperties":{
                        "properties":{
                            "sheetId": sheet_id,
                            "title": new_name
                        },
                        "fields": "title"
                    }
                }
            ]
            
        }
        
        result = self.sheet_service.batchUpdate (
            spreadsheetId = spreadsheet_id,
            body = request_body
        ).execute()
        
        return result
    
    
    def read_worksheet(self,spreadsheet_id:str,worksheet_name:str):
        range_name = f"{worksheet_name}!A1:ZZZ"
        
        result = self.sheet_service.values().get(
            spreadsheetId =spreadsheet_id,
            range = range_name,
        ).execute()
        
        rows = result.get("values",[])
        
        if not rows:
            return []
        
        column_names = rows[0]
        
        data = [dict(zip(column_names,row) for row in rows[1:])]
        
        return data
    
    def write_to_worksheet(self,spreadsheet_id:str,worksheet_name: str,data:List[Dict[str,Any]],start_cell: str="A1"):
        
        #headers = list(data[0].keys())
        
        #headers = list(set(key for row in data for key in row.keys()))
        headers = []
        for row in data:
            for key in row.keys():
                if key not in headers:
                    headers.append(key)
        
        
        values = [headers]
        
        
        # for row in data:
        #     values.append(list(row.values()))
        
        for row in data:
            row_values = []
            
            for header in headers:
                row.values.append(row.get(header,""))
            
            values.append(row_values)    
            
        range_name = f"{worksheet_name}!{start_cell}"
        
        body = {"values":values}
        
        self.sheet_service.values().update(
            spreadsheetId =spreadsheet_id,
            range=range_name,
            valueInputOptin="USER_ENTERED",
            body=body
        ).execute()
        
        
    def append_worksheet(self,spreadsheet_id: str,worksheet_name: str,records:List[Dict[str,Any]]):
        
        existing_data = self.read_worksheet(spreadsheet_id,worksheet_name)
        
        existing_headers = list(existing_data[0].keys()) if existing_data else []
        new_records = []
        new_headers = set()
        
        for record in records:
            
            row_values = [str(record.get(header,"")) for header in existing_headers]
            record_new_headers = [key for key in record.keys() if key not in existing_headers]
            
            new_records.append(record_new_headers)
            row_values.extend(
                [
                    str(record.get(header,"")) for header in record_new_headers
                ]
            )
            new_records.append(row_values)
               
        start_row = len(existing_data) + 1
        range_name = f"{worksheet_name}!A{start_row}"
        
        body = {"values": new_records}
        
        self.sheet_service.values.append(
            spreadsheetId = spreadsheet_id,
            range = range_name,
            valueInputOption = "USER_ENTERED",
            insertDataOption = "Insert_Rows",
            body=body
        ).execute()
        
        # Update the headers if new columns were added
        
        if new_headers:
            all_headers = existing_headers + list(new_headers)
            
            headers_range = f"{worksheet_name}!{chr(ord('A') + len(existing_headers))}"
            
            headers_body = {
                "values": list(new_headers)
            }
            
            self.sheet_service.values().update(
                spreadsheetId = spreadsheet_id,
                range = headers_range,
                valueInputOption = "USER_ENTERED",
                body = headers_body 
            ).execute()
            
            
            
        
        
        
        
            
            
            
            
            
            
        
        
        
        
        
        
        
            
        
        
        
        
        
        
        
    
    
    
        
        
        
        
    
    
        
        
        
        
    
    
        
        
    