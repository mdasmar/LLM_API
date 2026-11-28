import time
from fastapi import HTTPException
from src.llm_api.config import settings

#This dict is just a demo for database
request_history:dict[str,list[float]]={}

def check_rate_limit(user_id:str):
    """Allows a limited no of requests for any user within a time window"""

    curr_time=time.time()
    if user_id not in request_history:
        request_history[user_id]=[]

    request_history[user_id]=[timestamp for timestamp in request_history[user_id] if curr_time-timestamp<settings.rate_window_seconds]
    if len(request_history[user_id])>=settings.rate_limit:
        raise HTTPException(status_code=429,
                            detail="Rate limit reached. Wait for some time")

    request_history[user_id].append(curr_time)




