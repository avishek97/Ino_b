from pydantic_settings import BaseSettings, SettingsConfigDict
from dotenv import load_dotenv
import os

class Settings(BaseSettings):
    model_config = SettingsConfigDict(extra='ignore')
    DATABASE_URL: str
    ENVIRONMENT: str = os.getenv("APP_ENV")

settings = Settings()