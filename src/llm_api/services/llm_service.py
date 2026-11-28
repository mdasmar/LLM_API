import asyncio

async def llm(message:str,temperature:float):
    """LLM which responds to user queries"""
    
    response=f"AI is providing this answer for:{message},temperature:{temperature}"
    return  f"Response:{response}"

async def retry(message:str,temperature:float=0.7,max_retry:int=3)->str:
    """Retries model invoke if response is not generated"""
    for attempt in range(1,max_retry+1):
        try:
            return await llm(message,temperature)
        except Exception:
            if attempt==max_retry:
                raise

async def stream(message:str,temperature:float=0.7):
    """Generates Streaming response"""

    response=f"AI is providing this answer for:{message},temperature:{temperature}"

    for word in response.split():
        await asyncio.sleep(0.1)
        yield word+" "
