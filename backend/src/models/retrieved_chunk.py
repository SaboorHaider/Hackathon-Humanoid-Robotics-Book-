from pydantic import BaseModel, Field, validator
from typing import Dict, Any


class RetrievedChunk(BaseModel):
    """
    Book content segments retrieved from the vector database that are relevant to the user's query
    """
    id: str = Field(
        ...,
        description="Unique identifier for the chunk",
        example="chunk_001"
    )
    content: str = Field(
        ...,
        description="The text content of the chunk",
        min_length=1,
        example="Chapter 3 discusses the psychological aspects of survival in extreme environments..."
    )
    source_title: str = Field(
        ...,
        description="Title of the source document",
        example="Survival Psychology"
    )
    page_reference: str = Field(
        ...,
        description="Page or chapter reference in the source",
        example="Chapter 3, Page 45"
    )
    similarity_score: float = Field(
        ...,
        description="Similarity score to the user's query",
        ge=0.0,
        le=1.0,
        example=0.85
    )
    metadata: Dict[str, Any] = Field(
        default_factory=dict,
        description="Additional metadata about the chunk"
    )

    @validator('id')
    def validate_id(cls, v):
        if not v or len(v.strip()) == 0:
            raise ValueError('id must not be empty')
        return v

    @validator('content')
    def validate_content(cls, v):
        if not v or len(v.strip()) == 0:
            raise ValueError('content must not be empty')
        return v

    @validator('similarity_score')
    def validate_similarity_score(cls, v):
        if v < 0.0 or v > 1.0:
            raise ValueError('similarity_score must be between 0.0 and 1.0')
        return v