from pydantic import BaseModel, Field, validator
from typing import Optional, Dict, Any


class QueryRequest(BaseModel):
    """
    Represents a user query with optional contextual information
    """
    query: str = Field(
        ...,
        description="The user's question or query text",
        min_length=1,
        max_length=1000,
        example="How do I configure the robot's movement parameters?"
    )
    context: Optional[str] = Field(
        None,
        description="Additional context such as selected text or page content",
        max_length=5000,
        example="The robot's movement parameters can be configured through the configuration file..."
    )
    page_url: Optional[str] = Field(
        None,
        description="The URL of the current page for context",
        example="http://localhost:3000/docs/robot-configuration"
    )
    metadata: Optional[Dict[str, Any]] = Field(
        None,
        description="Additional metadata for the query",
        example={"user_agent": "Mozilla/5.0...", "timestamp": "2023-10-01T12:00:00Z"}
    )

    @validator('query')
    def validate_query_length(cls, v):
        if len(v) < 1 or len(v) > 1000:
            raise ValueError('Query must be between 1 and 1000 characters')
        return v

    @validator('context')
    def validate_context_length(cls, v):
        if v and len(v) > 5000:
            raise ValueError('Context must be less than 5000 characters')
        return v