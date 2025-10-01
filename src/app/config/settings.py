# src/app/config/settings.py
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    ENV: str = "dev"
    OPENAI_API_KEY: str | None = None
    OPENAI_MODEL: str = "gpt-4o-mini"
    HOST: str = "0.0.0.0"
    PORT: int = 8080

    class Config:
        env_file = ".env"
