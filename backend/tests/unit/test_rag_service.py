import pytest
import asyncio
from unittest.mock import AsyncMock, MagicMock, patch
from src.models.query_request import QueryRequest
from src.services.rag_service import RAGService
from src.services.qdrant_service import QdrantService
from src.services.openai_service import OpenAIService


@pytest.fixture
def mock_qdrant_service():
    """Mock Qdrant service for testing."""
    service = AsyncMock(spec=QdrantService)
    service.retrieve_chunks.return_value = []
    return service


@pytest.fixture
def mock_openai_service():
    """Mock OpenAI service for testing."""
    service = AsyncMock(spec=OpenAIService)
    service.generate_embedding.return_value = [0.1, 0.2, 0.3]
    service.generate_response.return_value = "Test response"
    return service


@pytest.fixture
def rag_service(mock_qdrant_service, mock_openai_service):
    """Create a RAG service instance with mocked dependencies."""
    service = RAGService()
    service.qdrant_service = mock_qdrant_service
    service.openai_service = mock_openai_service
    return service


@pytest.mark.asyncio
async def test_process_query_success(rag_service, mock_qdrant_service, mock_openai_service):
    """Test successful query processing."""
    # Arrange
    query_request = QueryRequest(
        query="What is the main theme of the book?",
        max_chunks=5,
        similarity_threshold=0.7,
        temperature=0.3
    )

    # Act
    with patch.object(rag_service, '_validate_query', return_value=None):
        with patch.object(rag_service, '_calculate_confidence', return_value=0.9):
            result = await rag_service.process_query(query_request)

    # Assert
    assert result is not None
    assert result.answer == "Test response"
    mock_openai_service.generate_embedding.assert_called_once()
    mock_qdrant_service.retrieve_chunks.assert_called_once()


@pytest.mark.asyncio
async def test_process_query_validation_error(rag_service):
    """Test query processing with validation error."""
    # Arrange
    query_request = QueryRequest(
        query="",  # Invalid query (empty)
        max_chunks=5,
        similarity_threshold=0.7,
        temperature=0.3
    )

    # Act & Assert
    with pytest.raises(Exception):
        await rag_service.process_query(query_request)


@pytest.mark.asyncio
async def test_calculate_confidence_with_chunks():
    """Test confidence calculation with retrieved chunks."""
    # Arrange
    from src.models.retrieved_chunk import RetrievedChunk

    chunks = [
        RetrievedChunk(
            id="chunk1",
            content="Test content 1",
            source_title="Test Source",
            page_reference="Page 1",
            similarity_score=0.8
        ),
        RetrievedChunk(
            id="chunk2",
            content="Test content 2",
            source_title="Test Source",
            page_reference="Page 2",
            similarity_score=0.6
        )
    ]

    # Act
    confidence = rag_service._calculate_confidence(chunks)

    # Assert
    assert 0.0 < confidence <= 1.0


@pytest.mark.asyncio
async def test_calculate_confidence_no_chunks():
    """Test confidence calculation with no chunks."""
    # Act
    confidence = rag_service._calculate_confidence([])

    # Assert
    assert confidence == 0.1  # Low confidence when no chunks retrieved