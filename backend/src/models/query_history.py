from pydantic import BaseModel, Field, validator
from typing import Optional
from datetime import datetime
from .agent_response import AgentResponse


class QueryHistory(BaseModel):
    """
    Record of user queries and system responses for analytics and debugging
    """
    id: str = Field(
        ...,
        description="Unique identifier for the query record",
        example="query_hist_12345"
    )
    user_query: str = Field(
        ...,
        description="Original user query",
        min_length=1,
        example="What is the main theme of the book?"
    )
    response: AgentResponse = Field(
        ...,
        description="The system's response to the query"
    )
    timestamp: datetime = Field(
        default_factory=datetime.utcnow,
        description="Time when query was processed"
    )
    user_id: Optional[str] = Field(
        None,
        description="Optional user identifier",
        example="user_67890"
    )
    session_id: Optional[str] = Field(
        None,
        description="Session identifier for grouping related queries",
        example="session_abc123"
    )

    @validator('id')
    def validate_id(cls, v):
        if not v or len(v.strip()) == 0:
            raise ValueError('id must not be empty')
        return v

    @validator('user_query')
    def validate_user_query(cls, v):
        if not v or len(v.strip()) == 0:
            raise ValueError('user_query must not be empty')
        return v

    @validator('response')
    def validate_response(cls, v):
        if v is None:
            raise ValueError('response must be a valid AgentResponse object')
        return v

    @validator('timestamp')
    def validate_timestamp(cls, v):
        if v is None:
            raise ValueError('timestamp must not be None')
        return v