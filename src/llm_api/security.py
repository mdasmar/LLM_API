from fastapi import Depends,HTTPException
from fastapi.security import APIKeyHeader
from src.llm_api.config import settings

api_key_header=APIKeyHeader(name="X-API-KEY",
                            auto_error=False)

def verify(api_key:str|None=Depends(api_key_header))->str|None:
    """Verifies the api key is valid or not"""

    if api_key!=settings.api_key:
        raise HTTPException(status_code=401,
                            detail="Invalid API key")

    return api_key