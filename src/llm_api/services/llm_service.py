import asyncio
from langchain_groq import ChatGroq
from src.llm_api.config import settings

LLM=ChatGroq(model=settings.llm_model,api_key=settings.api_key)

async def llm(message:str):
    """LLM which responds to user queries"""
    
    response=LLM.invoke(message)
    return  f"Response:{response.content}"

async def retry(message:str,temperature:float=0.7,max_retry:int=3)->str:
    """Retries model invoke if response is not generated"""
    for attempt in range(1,max_retry+1):
        try:
            return await llm(message)
        except Exception:
            if attempt==max_retry:
                raise

async def stream(message:str):
    """Generates Streaming response"""

    response=LLM.invoke(message)

    for word in response.split():
        await asyncio.sleep(0.1)
        yield word
