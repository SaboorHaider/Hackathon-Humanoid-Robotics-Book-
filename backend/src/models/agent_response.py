from pydantic import BaseModel, Field, validator
from typing import List
from datetime import datetime
from .retrieved_chunk import RetrievedChunk


class AgentResponse(BaseModel):
    """
    The AI-generated answer based on the retrieved chunks, with optional metadata about sources
    """
    answer: str = Field(
        ...,
        description="The AI-generated answer to the user's query",
        min_length=1,
        example="The main theme of the book is the exploration of human nature in extreme circumstances."
    )
    source_chunks: List[RetrievedChunk] = Field(
        default_factory=list,
        description="List of chunks that were used to generate the answer"
    )
    confidence: float = Field(
        ...,
        description="Confidence score of the response",
        ge=0.0,
        le=1.0,
        example=0.92
    )
    timestamp: datetime = Field(
        default_factory=datetime.utcnow,
        description="Time when the response was generated"
    )
    query_id: str = Field(
        ...,
        description="ID linking this response to the original query",
        example="query_12345"
    )

    @validator('answer')
    def validate_answer(cls, v):
        if not v or len(v.strip()) == 0:
            raise ValueError('answer must not be empty')
        return v


    @validator('confidence')
    def validate_confidence(cls, v):
        if v < 0.0 or v > 1.0:
            raise ValueError('confidence must be between 0.0 and 1.0')
        return v

    @validator('timestamp')
    def validate_timestamp(cls, v):
        if v is None:
            raise ValueError('timestamp must not be None')
        return v