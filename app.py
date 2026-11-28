from src.llm_api.config import settings
from src.llm_api.models import chatRequest,Response
from src.llm_api.rate_limiter import check_rate_limit
from src.llm_api.security import verify
from src.llm_api.services.llm_service import retry,stream

from fastapi import FastAPI,BackgroundTasks,Depends,Header,HTTPException,Request
import json
import uvicorn
import asyncio
from pathlib import Path
from fastapi.responses import HTMLResponse,StreamingResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

app=FastAPI(title=settings.app_name,
            version="1.0.0")

BASE_DIR=Path(__file__).resolve().parent

app.mount("/static",
          StaticFiles(directory=BASE_DIR/"static"),
                      name="static")

templates=Jinja2Templates(directory=BASE_DIR/"template")

#In production database is used
idempotent_store:dict[str,Response]={}

def chat_logs(message:str,answer:str):
    """Saves logs of chats after API response"""
    with open(BASE_DIR/"logs.txt","a",encoding="utf-8")as file:
        file.write(json.dumps({"message":message,
                               "answer":answer},
                               ensure_ascii=False)+"\n")

@app.get("/",response_class=HTMLResponse)
async def home(request:Request):
    "UI interface"

    return templates.TemplateResponse(request=request,
                                      name="index.html",
                                      context={"app-name":settings.app_name,
                                               "environment":settings.environment})

@app.get("/health")
async def health():
    """Checks API is Live"""
    return {"status":"Healthy",
            "environment":settings.environment}

@app.post("/v1/chat",response_model=Response)
async def chat(request:chatRequest,bkgrnd_task:BackgroundTasks,api_key:str=Depends(verify),idempotency_key:str|None=Header(default=None,alias="Idempotency-key")):
    """Normal non streaming response"""
    check_rate_limit(api_key)
    if idempotency_key and idempotency_key in idempotent_store:
        response=idempotent_store[idempotency_key]
        return Response(answer=response.answer,
                        model=response.model,
                        cached=True)

    try:
        answer=await asyncio.wait_for(retry(message=request.message,
                                            temperature=request.temperature),
                                            timeout=8)

    except asyncio.TimeoutError:
        raise HTTPException(status_code=504,
                            detail="Request time out")
    except Exception as e:
        raise HTTPException(status_code=503,
                            detail=f"Error {e}")
    response=Response(answer=answer,
                      model=settings.llm_model,
                      cached=False)
    if idempotency_key:
        idempotent_store[idempotency_key]=response

    bkgrnd_task.add_task(chat_logs,
                         request.message,
                         answer)
    
    return response

@app.post("/v1/stream")
async def stream_chat(request:chatRequest,api_key:str=Depends(verify)):
    "Streaming response"
    check_rate_limit(api_key)

    return StreamingResponse(stream(request.message,request.temperature),
                             media_type="text/event-stream",
                             headers={"cache-control":"no-cache",
                                      "connection":"keep-alive"})


if __name__=="__main__":
    uvicorn.run("app:app",
                host="127.0.0.1",
                port=8080,
                reload=True)
        


