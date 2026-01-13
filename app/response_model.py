from fastapi.responses import JSONResponse
from typing import Any

def build_response(data : Any, status_code : int, message : str, status: bool, error : Any):
    data = {"data" : data, "message" : message, 'status' : status, "error" : error}
    return JSONResponse(content=data, status_code=status_code)