from fastapi import APIRouter, Depends, HTTPException, status
from typing import Dict, Any
import uuid
import time
from ..models.query_request import QueryRequest
from ..models.query_response import QueryResponse
from ..models.error_response import ErrorResponse
from ..services.rag_service import RAGService
from ..config.settings import settings
from ..utils.exceptions import BadRequestException, InternalServerErrorException
from ..utils.validation import validate_query_length, sanitize_input
from ..utils.logging import get_logger


router = APIRouter(prefix="/api/v1", tags=["RAG Agent"])


# Initialize the RAG service
rag_service = RAGService()
logger = get_logger(__name__)


@router.on_event("startup")
async def startup_event():
    """
    Initialize the RAG service on startup.
    """
    try:
        await rag_service.initialize_services()
    except Exception as e:
        # Log the error but don't prevent the application from starting
        # This allows the app to start even if external services aren't available
        logger.warning(f"RAG service initialization failed: {str(e)}. Service will initialize on first use.")


@router.post("/ask", response_model=QueryResponse, summary="Ask a question to the RAG agent")
async def ask_question(query_request: QueryRequest) -> QueryResponse:
    """
    Submit a question to the RAG agent to get an answer based on book content.

    Args:
        query_request: QueryRequest object containing the user's query and parameters

    Returns:
        QueryResponse object with the answer and source information
    """
    start_time = time.time()
    query_id = f"query_{int(time.time() * 1000000)}"  # Generate unique query ID

    logger.info(f"Processing query {query_id}: {query_request.query[:50]}...")

    try:
        # Process the query through the RAG service
        agent_response = await rag_service.process_query(query_request)

        # Convert the agent_response to QueryResponse format
        query_response = QueryResponse(
            response=agent_response.answer,
            sources=[chunk.source for chunk in agent_response.source_chunks] if agent_response.source_chunks else [],
            confidence=agent_response.confidence,
            timestamp=agent_response.timestamp,
            query_id=query_id
        )

        processing_time = time.time() - start_time
        logger.info(f"Query {query_id} processed successfully in {processing_time:.2f}s")

        return query_response
    except Exception as e:
        processing_time = time.time() - start_time
        logger.error(f"Error processing query {query_id} after {processing_time:.2f}s: {str(e)}")
        raise InternalServerErrorException(f"Failed to process query: {str(e)}")


@router.post("/query", response_model=QueryResponse, summary="Submit a query to the RAG agent")
async def query_endpoint(query_request: QueryRequest) -> QueryResponse:
    """
    Submit a query to the RAG agent with optional context and return a response.

    Args:
        query_request: QueryRequest object containing the query and optional context

    Returns:
        QueryResponse object with the AI-generated response
    """
    start_time = time.time()
    query_id = f"query_{int(time.time() * 1000000)}"  # Generate unique query ID

    logger.info(f"Processing query {query_id}: {query_request.query[:50]}...")

    try:
        # Process the query through the RAG service
        agent_response = await rag_service.process_query(query_request)

        # Convert the agent_response to QueryResponse format
        query_response = QueryResponse(
            response=agent_response.answer,
            sources=[chunk.source for chunk in agent_response.source_chunks] if agent_response.source_chunks else [],
            confidence=agent_response.confidence,
            timestamp=agent_response.timestamp,
            query_id=query_id
        )

        processing_time = time.time() - start_time
        logger.info(f"Query {query_id} processed successfully in {processing_time:.2f}s")

        return query_response
    except Exception as e:
        processing_time = time.time() - start_time
        logger.error(f"Error processing query {query_id} after {processing_time:.2f}s: {str(e)}")
        raise InternalServerErrorException(f"Failed to process query: {str(e)}")


@router.post("/validate-query", summary="Validate a query without processing it")
async def validate_query(query_request: QueryRequest) -> Dict[str, Any]:
    """
    Validate a query without processing it.

    Args:
        query_request: QueryRequest object to validate

    Returns:
        Dictionary with validation results
    """
    try:
        # Perform basic validation checks
        is_valid = validate_query_length(query_request.query)
        sanitized = sanitize_input(query_request.query)

        return {
            "is_valid": is_valid,
            "sanitized_query": sanitized,
            "original_length": len(query_request.query),
            "sanitized_length": len(sanitized)
        }
    except Exception as e:
        raise InternalServerErrorException(f"Failed to validate query: {str(e)}")


@router.get("/config", summary="Get current configuration")
async def get_config() -> Dict[str, Any]:
    """
    Get the current configuration of the RAG agent.

    Returns:
        Dictionary with current configuration
    """
    try:
        return {
            "openai_model": settings.openai_model,
            "temperature": settings.temperature,
            "max_tokens": settings.max_tokens,
            "top_k": settings.top_k,
            "similarity_threshold": settings.similarity_threshold,
            "qdrant_collection": settings.qdrant_collection_name
        }
    except Exception as e:
        raise InternalServerErrorException(f"Failed to get configuration: {str(e)}")


@router.get("/health/rag", summary="RAG-specific health check")
async def rag_health_check() -> Dict[str, Any]:
    """
    Health check for the RAG service specifically.

    Returns:
        Dictionary with health status
    """
    try:
        # Check if we can access the underlying services
        is_openai_accessible = await rag_service.openai_service.validate_model_access()

        return {
            "status": "healthy",
            "services": {
                "openai": {"accessible": is_openai_accessible},
                "qdrant": {"status": "checking..."}  # We could add more specific checks here
            },
            "timestamp": "2025-12-25T10:00:00Z"  # In a real implementation, use current timestamp
        }
    except Exception as e:
        raise InternalServerErrorException(f"RAG health check failed: {str(e)}")