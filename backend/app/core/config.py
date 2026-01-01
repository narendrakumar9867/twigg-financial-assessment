import os
from pydantic_settings import BaseSettings
from typing import Optional
from pathlib import Path

class Settings(BaseSettings):
    PROJECT_NAME: str = "twigg financial"
    API_V1_PREFIX: str = "/api"
    DEBUG: bool = True
    
    POSTGRES_USER: str = "twigg_user"
    POSTGRES_PASSWORD: str = "twigg_password"
    POSTGRES_DB: str = "twigg_financial"
    POSTGRES_HOST: str = "localhost"
    POSTGRES_PORT: int = 5432
    DATABASE_URL: Optional[str] = None
    
    REDIS_HOST: str = "redis"
    REDIS_PORT: int = 6379
    REDIS_URL: Optional[str] = None
    
    APP_ENV: str = "development"
    LOG_LEVEL: str = "INFO"
    
    OPENAI_API_KEY: str = ""
    
    CACHE_TTL: int = 300
    CACHE_ENABLED: bool = True
    
    class Config:
        env_file = '.env'
        env_file_encoding = 'utf-8'
        case_sensitive = True
    
    def get_database_url(self) -> str:
        return self.DATABASE_URL or (
            f"postgresql://{self.POSTGRES_USER}:{self.POSTGRES_PASSWORD}@{self.POSTGRES_HOST}:{self.POSTGRES_PORT}/{self.POSTGRES_DB}"
        )
    
    def get_redis_url(self) -> str:
        return self.REDIS_URL or f"redis://{self.REDIS_HOST}:{self.REDIS_PORT}/0"
        
settings = Settings()