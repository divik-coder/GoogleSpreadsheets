from functools import wraps
from googleapiclient.errors import HttpError
from fastapi import HTTPException


def handle_functions(func):
    @wraps(func)
    def wrapper(*args,**kargs):
        try:
            return func(*args,**kargs)
        except HttpError as error:
              raise HTTPException(status_code=error.resp.status,detail=str((error)))
        except Exception as e:
            raise HTTPException(status_code=e.resp.status,detail=str(e))
            
    return wrapper

