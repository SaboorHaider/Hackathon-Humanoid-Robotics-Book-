import os
from typing import Optional
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()


class Config:
    """Configuration for the retrieval module."""

    # Qdrant Configuration
    QDRANT_URL: str = os.getenv("QDRANT_URL", "")
    QDRANT_API_KEY: str = os.getenv("QDRANT_API_KEY", "")
    COLLECTION_NAME: str = os.getenv("COLLECTION_NAME", "rag_embedding")

    # Cohere Configuration
    COHERE_API_KEY: str = os.getenv("COHERE_API_KEY", "")

    # Retrieval Configuration
    DEFAULT_TOP_K: int = int(os.getenv("DEFAULT_TOP_K", "5"))
    DEFAULT_MIN_SCORE: float = float(os.getenv("DEFAULT_MIN_SCORE", "0.3"))
    DEFAULT_TIMEOUT: int = int(os.getenv("DEFAULT_TIMEOUT", "30"))

    # Validation Configuration
    DEFAULT_TEST_QUERY: str = os.getenv("DEFAULT_TEST_QUERY", "humanoid robot navigation")
    DEFAULT_NUM_TESTS: int = int(os.getenv("DEFAULT_NUM_TESTS", "10"))

    @classmethod
    def validate(cls) -> None:
        """Validate that all required configuration values are present."""
        errors = []

        if not cls.QDRANT_URL:
            errors.append("QDRANT_URL is required")
        if not cls.QDRANT_API_KEY:
            errors.append("QDRANT_API_KEY is required")
        if not cls.COHERE_API_KEY:
            errors.append("COHERE_API_KEY is required")
        if not cls.COLLECTION_NAME:
            errors.append("COLLECTION_NAME is required")

        if errors:
            raise ValueError(f"Configuration validation failed: {'; '.join(errors)}")