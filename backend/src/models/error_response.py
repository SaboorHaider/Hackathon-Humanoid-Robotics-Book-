from pydantic import BaseModel, Field, validator
from typing import Optional, Dict, Any
from datetime import datetime


class ErrorResponse(BaseModel):
    """
    Represents an error response from the backend
    """
    error_code: str = Field(
        ...,
        description="Standardized error code",
        max_length=50,
        example="QUERY_PROCESSING_ERROR"
    )
    message: str = Field(
        ...,
        description="Human-readable error message",
        min_length=1,
        max_length=500,
        example="The query could not be processed due to an internal error"
    )
    details: Optional[Dict[str, Any]] = Field(
        None,
        description="Additional error details for debugging",
        example={"internal_error": "Timeout occurred while processing query"}
    )
    timestamp: datetime = Field(
        default_factory=datetime.utcnow,
        description="ISO timestamp of when the error occurred"
    )

    @validator('error_code')
    def validate_error_code(cls, v):
        if not v or len(v.strip()) == 0 or len(v) > 50:
            raise ValueError('Error code must be between 1 and 50 characters')
        return v

    @validator('message')
    def validate_message(cls, v):
        if not v or len(v.strip()) == 0 or len(v) > 500:
            raise ValueError('Message must be between 1 and 500 characters')
        return v

    @validator('timestamp')
    def validate_timestamp(cls, v):
        if v is None:
            raise ValueError('Timestamp must not be None')
        return v