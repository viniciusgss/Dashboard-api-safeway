from pydantic_settings import BaseSettings
from typing import List
import os

class Settings(BaseSettings):
    api_title: str = "SafeWay API"
    api_version: str = "1.0.0"
    api_description: str = "API para análise de dados de acidentes de trânsito"
    debug: bool = True
    cors_origins: List[str] = [
        "http://localhost:3000",
        "http://localhost:8000",
        "http://localhost:3001"
    ]
    json_data_path: str = "../upload/datatran_consolidado.json"
    
    class Config:
        env_file = ".env"
        case_sensitive = False

settings = Settings()
