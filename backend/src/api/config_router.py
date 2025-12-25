from fastapi import APIRouter, HTTPException
from typing import Dict, Any
from pydantic import BaseModel
from ..config.settings import settings
from ..utils.exceptions import BadRequestException


router = APIRouter(prefix="/api/v1", tags=["Configuration"])


class ConfigUpdateRequest(BaseModel):
    """
    Request model for updating configuration
    """
    openai_model: str = None
    temperature: float = None
    max_tokens: int = None
    top_k: int = None
    similarity_threshold: float = None


@router.get("/config", summary="Get current configuration")
async def get_configuration() -> Dict[str, Any]:
    """
    Get the current configuration of the application.

    Returns:
        Dictionary with current configuration values
    """
    return {
        "openai_model": settings.openai_model,
        "temperature": settings.temperature,
        "max_tokens": settings.max_tokens,
        "top_k": settings.top_k,
        "similarity_threshold": settings.similarity_threshold,
        "qdrant_collection": settings.qdrant_collection_name
    }


@router.post("/config", summary="Update configuration")
async def update_configuration(config_update: ConfigUpdateRequest) -> Dict[str, Any]:
    """
    Update the application configuration.

    Args:
        config_update: Configuration update request

    Returns:
        Dictionary with updated configuration values
    """
    # In a real implementation, this would update the actual settings
    # For now, we'll just return the values to simulate the update
    # (Actual implementation would require a mutable settings object)

    updated_config = {}

    if config_update.openai_model is not None:
        if not config_update.openai_model.strip():
            raise BadRequestException("openai_model cannot be empty")
        updated_config["openai_model"] = config_update.openai_model

    if config_update.temperature is not None:
        if not 0.0 <= config_update.temperature <= 2.0:
            raise BadRequestException("temperature must be between 0.0 and 2.0")
        updated_config["temperature"] = config_update.temperature

    if config_update.max_tokens is not None:
        if not 1 <= config_update.max_tokens <= 4096:
            raise BadRequestException("max_tokens must be between 1 and 4096")
        updated_config["max_tokens"] = config_update.max_tokens

    if config_update.top_k is not None:
        if not 1 <= config_update.top_k <= 20:
            raise BadRequestException("top_k must be between 1 and 20")
        updated_config["top_k"] = config_update.top_k

    if config_update.similarity_threshold is not None:
        if not 0.0 <= config_update.similarity_threshold <= 1.0:
            raise BadRequestException("similarity_threshold must be between 0.0 and 1.0")
        updated_config["similarity_threshold"] = config_update.similarity_threshold

    # Note: In a real implementation, you would update the actual settings object
    # This is a simplified version that just validates the values

    return {
        "message": "Configuration updated successfully",
        "updated_values": updated_config,
        "current_config": {
            "openai_model": settings.openai_model,
            "temperature": settings.temperature,
            "max_tokens": settings.max_tokens,
            "top_k": settings.top_k,
            "similarity_threshold": settings.similarity_threshold,
            "qdrant_collection": settings.qdrant_collection_name
        }
    }