from fastapi import APIRouter
from datetime import datetime
from typing import Dict, Any


router = APIRouter()


@router.get("/health", summary="Health check endpoint")
async def health_check() -> Dict[str, Any]:
    """
    Health check endpoint to verify the service is running.

    Returns:
        Dict containing status and timestamp
    """
    return {
        "status": "healthy",
        "timestamp": datetime.utcnow().isoformat()
    }


@router.get("/", include_in_schema=False)
async def root() -> Dict[str, str]:
    """
    Root endpoint that returns a welcome message.

    Returns:
        Dict containing welcome message
    """
    return {"message": "RAG Agent API is running. Visit /docs for API documentation."}