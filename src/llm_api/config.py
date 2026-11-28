from pydantic_settings import BaseSettings,SettingsConfigDict
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]

class Settings(BaseSettings):
    """
    Central place for application configuration
    """
    app_name:str="LLM_API"
    environment:str
    api_key:str
    llm_model:str
    rate_limit:int=5
    rate_window_seconds:int=60

    model_config=SettingsConfigDict(env_file=BASE_DIR/".env",
                                    extra="ignore")

settings=Settings()

