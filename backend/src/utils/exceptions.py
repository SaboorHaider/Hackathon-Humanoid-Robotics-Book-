"""
Custom exceptions for the RAG agent application
"""
from typing import Optional
from fastapi import HTTPException, status


class RAGException(Exception):
    """
    Base exception class for RAG-related errors
    """
    def __init__(self, message: str, error_code: Optional[str] = None):
        self.message = message
        self.error_code = error_code or "RAG_ERROR"
        super().__init__(self.message)


class ConfigurationError(RAGException):
    """
    Exception raised when there's a configuration issue
    """
    def __init__(self, message: str):
        super().__init__(message, "CONFIG_ERROR")


class VectorDBError(RAGException):
    """
    Exception raised when there's an issue with the vector database
    """
    def __init__(self, message: str):
        super().__init__(message, "VECTOR_DB_ERROR")


class OpenAIError(RAGException):
    """
    Exception raised when there's an issue with the OpenAI service
    """
    def __init__(self, message: str):
        super().__init__(message, "OPENAI_ERROR")


class ValidationError(RAGException):
    """
    Exception raised when there's a validation error
    """
    def __init__(self, message: str):
        super().__init__(message, "VALIDATION_ERROR")


class RetrievalError(RAGException):
    """
    Exception raised when there's an issue with content retrieval
    """
    def __init__(self, message: str):
        super().__init__(message, "RETRIEVAL_ERROR")


class GenerationError(RAGException):
    """
    Exception raised when there's an issue with response generation
    """
    def __init__(self, message: str):
        super().__init__(message, "GENERATION_ERROR")


# HTTP Exception classes for API responses
class BadRequestException(HTTPException):
    """
    HTTP 400 Bad Request exception
    """
    def __init__(self, detail: str = "Bad Request"):
        super().__init__(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail={"error": detail, "code": "BAD_REQUEST"}
        )


class NotFoundException(HTTPException):
    """
    HTTP 404 Not Found exception
    """
    def __init__(self, detail: str = "Not Found"):
        super().__init__(
            status_code=status.HTTP_404_NOT_FOUND,
            detail={"error": detail, "code": "NOT_FOUND"}
        )


class InternalServerErrorException(HTTPException):
    """
    HTTP 500 Internal Server Error exception
    """
    def __init__(self, detail: str = "Internal Server Error"):
        super().__init__(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail={"error": detail, "code": "INTERNAL_ERROR"}
        )


class ServiceUnavailableException(HTTPException):
    """
    HTTP 503 Service Unavailable exception
    """
    def __init__(self, detail: str = "Service Unavailable"):
        super().__init__(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail={"error": detail, "code": "SERVICE_UNAVAILABLE"}
        )