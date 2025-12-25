from pydantic import BaseModel, Field, validator
from typing import Optional


class AgentConfig(BaseModel):
    """
    Configuration parameters for the OpenAI agent and retrieval process
    """
    openai_model: str = Field(
        "gpt-4-turbo",
        description="OpenAI model to use",
        example="gpt-4-turbo"
    )
    temperature: float = Field(
        0.3,
        description="Default temperature for responses",
        ge=0.0,
        le=2.0,
        example=0.3
    )
    max_tokens: int = Field(
        1000,
        description="Maximum tokens in response",
        ge=1,
        le=4096,
        example=1000
    )
    top_k: int = Field(
        5,
        description="Number of chunks to retrieve",
        ge=1,
        le=20,
        example=5
    )
    qdrant_collection: str = Field(
        ...,
        description="Name of the Qdrant collection to search",
        min_length=1,
        example="book_chunks"
    )
    similarity_threshold: float = Field(
        0.7,
        description="Default similarity threshold",
        ge=0.0,
        le=1.0,
        example=0.7
    )

    @validator('openai_model')
    def validate_openai_model(cls, v):
        # Basic validation - in a real implementation you might check against a list of valid models
        if not v or len(v.strip()) == 0:
            raise ValueError('openai_model must not be empty')
        return v

    @validator('temperature')
    def validate_temperature(cls, v):
        if v < 0.0 or v > 2.0:
            raise ValueError('temperature must be between 0.0 and 2.0')
        return v

    @validator('max_tokens')
    def validate_max_tokens(cls, v):
        if v < 1 or v > 4096:
            raise ValueError('max_tokens must be between 1 and 4096')
        return v

    @validator('top_k')
    def validate_top_k(cls, v):
        if v < 1 or v > 20:
            raise ValueError('top_k must be between 1 and 20')
        return v

    @validator('qdrant_collection')
    def validate_qdrant_collection(cls, v):
        if not v or len(v.strip()) == 0:
            raise ValueError('qdrant_collection must not be empty')
        return v

    @validator('similarity_threshold')
    def validate_similarity_threshold(cls, v):
        if v < 0.0 or v > 1.0:
            raise ValueError('similarity_threshold must be between 0.0 and 1.0')
        return v