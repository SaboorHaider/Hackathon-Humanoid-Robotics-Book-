from fastapi import APIRouter, HTTPException, status
from typing import Dict, Any
import time
from ..models.query_request import QueryRequest
from ..models.query_response import QueryResponse
from ..models.error_response import ErrorResponse
from ..services.rag_service import RAGService
from ..utils.exceptions import BadRequestException, InternalServerErrorException
from ..utils.validation import validate_query_length, sanitize_input
from ..utils.logging import get_logger


router = APIRouter(tags=["Query API"])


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


@router.post("/api/query", response_model=QueryResponse, summary="Submit a query to the RAG agent")
async def query_endpoint(query_request: QueryRequest) -> QueryResponse:
    """
    Submit a user query along with optional context to the RAG agent and returns a response.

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
    except BadRequestException as e:
        processing_time = time.time() - start_time
        logger.error(f"Bad request for query after {processing_time:.2f}s: {str(e)}")
        error_response = ErrorResponse(
            error_code="BAD_REQUEST",
            message=str(e),
            timestamp=time.time()
        )
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=error_response.dict())
    except Exception as e:
        processing_time = time.time() - start_time
        logger.error(f"Error processing query after {processing_time:.2f}s: {str(e)}")
        error_response = ErrorResponse(
            error_code="QUERY_PROCESSING_ERROR",
            message=f"Failed to process query: {str(e)}",
            timestamp=time.time()
        )
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=error_response.dict())


@router.get("/api/health", summary="Health check for the query API")
async def health_check() -> Dict[str, Any]:
    """
    Basic health check endpoint.

    Returns:
        Dictionary with health status
    """
    return {
        "status": "healthy",
        "timestamp": time.time(),
        "service": "Query API"
    }