from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    """
    Application settings loaded from environment variables
    """
    # OpenAI Configuration
    openai_api_key: str
    openai_model: str = "gpt-4-turbo"
    temperature: float = 0.3
    max_tokens: int = 1000

    # Qdrant Configuration
    qdrant_url: str
    qdrant_api_key: Optional[str] = None
    qdrant_collection_name: str = "book_chunks"

    # Application Configuration
    top_k: int = 5
    similarity_threshold: float = 0.7

    # FastAPI Configuration
    app_name: str = "RAG Agent API"
    debug: bool = False
    host: str = "0.0.0.0"
    port: int = 8000

    class Config:
        env_file = ".env"
        case_sensitive = False
        extra = "ignore"  # This ignores extra environment variables


# Create a singleton instance
# Load settings with explicit .env file path
import os
from pathlib import Path

# Try to load from backend directory specifically
env_file_path = Path(__file__).parent.parent / ".env"
if env_file_path.exists():
    settings = Settings(_env_file=str(env_file_path))
else:
    # If not found, use the default which will look for .env in current directory
    settings = Settings()