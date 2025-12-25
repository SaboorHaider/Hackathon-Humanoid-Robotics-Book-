from pydantic import BaseModel, Field, validator
from typing import List, Optional
from datetime import datetime


class QueryResponse(BaseModel):
    """
    Represents the response from the RAG agent to a user query
    """
    response: str = Field(
        ...,
        description="The AI-generated response to the query",
        min_length=1,
        example="To configure the robot's movement parameters, you need to modify the config.yaml file..."
    )
    sources: Optional[List[str]] = Field(
        default_factory=list,
        description="List of source documents used to generate the response",
        example=["/docs/robot-configuration.md", "/docs/movement-controls.md"]
    )
    confidence: Optional[float] = Field(
        None,
        description="Confidence score (0-1) of the response accuracy",
        ge=0.0,
        le=1.0,
        example=0.85
    )
    timestamp: datetime = Field(
        default_factory=datetime.utcnow,
        description="ISO timestamp of when the response was generated"
    )
    query_id: str = Field(
        ...,
        description="Identifier linking this response to the original query",
        example="query-12345"
    )

    @validator('response')
    def validate_response(cls, v):
        if not v or len(v.strip()) == 0:
            raise ValueError('Response must not be empty')
        return v

    @validator('confidence')
    def validate_confidence(cls, v):
        if v is not None and (v < 0.0 or v > 1.0):
            raise ValueError('Confidence must be between 0.0 and 1.0')
        return v

    @validator('timestamp')
    def validate_timestamp(cls, v):
        if v is None:
            raise ValueError('Timestamp must not be None')
        return v