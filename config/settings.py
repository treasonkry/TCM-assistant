import os
from typing import Optional
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    OPENAI_API_KEY: str = ""
    OPENAI_MODEL: str = "gpt-4"
    OPENAI_TEMPERATURE: float = 0.7
    OPENAI_MAX_TOKENS: int = 2000
    
    OLLAMA_BASE_URL: str = "http://localhost:11434"
    OLLAMA_MODEL: str = "qwen3:8b"
    OLLAMA_TEMPERATURE: float = 0.7
    OLLAMA_MAX_TOKENS: int = 2000
    
    OLLAMA_EMBEDDING_MODEL: str = "nomic-embed-text:137m-v1.5-fp16"
    
    VECTOR_STORE_PATH: str = "./data/vector_stores"
    KNOWLEDGE_BASE_PATH: str = "./data/knowledge"
    
    RAG_CHUNK_SIZE: int = 1000
    RAG_CHUNK_OVERLAP: int = 200
    RAG_TOP_K: int = 4
    
    MAX_TRAINING_WEEKS: int = 12
    DEFAULT_TRAINING_DAYS: int = 3
    
    LOG_LEVEL: str = "INFO"
    LOG_FILE: str = "./logs/app.log"
    
    class Config:
        env_file = ".env"
        case_sensitive = True

settings = Settings()
