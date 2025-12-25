import pytest
import asyncio
import sys
import os

# Add the backend directory to the Python path so imports work correctly
backend_dir = os.path.join(os.path.dirname(__file__), '..')
sys.path.insert(0, backend_dir)

from fastapi.testclient import TestClient
from unittest.mock import AsyncMock, patch
from main import app  # Import the FastAPI app from backend directory
from src.models.query_request import QueryRequest
from src.services.rag_service import RAGService


@pytest.fixture
def client():
    """Create a test client for the FastAPI app."""
    return TestClient(app)


@pytest.mark.asyncio
async def test_health_endpoint(client):
    """Test the health endpoint."""
    response = client.get("/health")
    assert response.status_code == 200
    data = response.json()
    assert "status" in data
    assert data["status"] == "healthy"
    assert "timestamp" in data


@pytest.mark.asyncio
async def test_root_endpoint(client):
    """Test the root endpoint."""
    response = client.get("/")
    assert response.status_code == 200
    data = response.json()
    assert "message" in data


@pytest.mark.asyncio
async def test_ask_endpoint_success(client):
    """Test the /api/v1/ask endpoint with mocked services."""
    # Arrange
    test_query = QueryRequest(
        query="What is the main theme of the book?",
        max_chunks=5,
        similarity_threshold=0.7,
        temperature=0.3
    )

    # Mock the RAG service to avoid external dependencies
    with patch('src.api.rag_router.rag_service') as mock_rag_service:
        # Mock response
        from src.models.agent_response import AgentResponse
        from src.models.retrieved_chunk import RetrievedChunk

        mock_response = AgentResponse(
            answer="The main theme of the book is survival in harsh conditions.",
            source_chunks=[
                RetrievedChunk(
                    id="chunk1",
                    content="The book discusses survival in harsh conditions.",
                    source_title="Survival Guide",
                    page_reference="Chapter 1",
                    similarity_score=0.85
                )
            ],
            confidence=0.9,
            query_id="test_query_123"
        )
        mock_rag_service.process_query = AsyncMock(return_value=mock_response)

        # Act
        response = client.post("/api/v1/ask", json=test_query.dict())

        # Assert
        assert response.status_code == 200
        data = response.json()
        assert "answer" in data
        assert "source_chunks" in data
        assert "confidence" in data
        assert data["answer"] == "The main theme of the book is survival in harsh conditions."


@pytest.mark.asyncio
async def test_ask_endpoint_validation_error(client):
    """Test the /api/v1/ask endpoint with invalid request."""
    # Arrange
    invalid_query = {
        "query": "",  # Invalid: empty query
        "max_chunks": 5,
        "similarity_threshold": 0.7
    }

    # Act
    response = client.post("/api/v1/ask", json=invalid_query)

    # Assert
    assert response.status_code == 422  # Validation error


@pytest.mark.asyncio
async def test_config_endpoint(client):
    """Test the /api/v1/config endpoint."""
    response = client.get("/api/v1/config")
    assert response.status_code == 200
    data = response.json()
    assert "openai_model" in data
    assert "temperature" in data
    assert "max_tokens" in data


@pytest.mark.asyncio
async def test_validate_query_endpoint(client):
    """Test the /api/v1/validate-query endpoint."""
    # Arrange
    test_query = QueryRequest(
        query="What is the main theme of the book?",
        max_chunks=5,
        similarity_threshold=0.7,
        temperature=0.3
    )

    # Act
    response = client.post("/api/v1/validate-query", json=test_query.dict())

    # Assert
    assert response.status_code == 200
    data = response.json()
    assert "is_valid" in data
    assert data["is_valid"] is True
    assert "sanitized_query" in data


@pytest.mark.asyncio
async def test_rag_health_endpoint(client):
    """Test the /api/v1/health/rag endpoint."""
    # Mock the service validation
    with patch('src.api.rag_router.rag_service.openai_service.validate_model_access') as mock_validate:
        mock_validate.return_value = True

        response = client.get("/api/v1/health/rag")
        assert response.status_code == 200
        data = response.json()
        assert "status" in data
        assert data["status"] == "healthy"