import pytest
import asyncio
from unittest.mock import AsyncMock, MagicMock, patch
from src.models.query_request import QueryRequest
from src.services.rag_service import RAGService
from src.services.qdrant_service import QdrantService
from src.services.openai_service import OpenAIService


@pytest.mark.asyncio
async def test_end_to_end_query_processing():
    """Test the full RAG pipeline from query to response."""
    # Arrange
    rag_service = RAGService()

    # Mock the services to avoid external dependencies in integration test
    with patch.object(QdrantService, '__init__', return_value=None):
        with patch.object(OpenAIService, '__init__', return_value=None):
            # Create mock instances
            mock_qdrant = AsyncMock(spec=QdrantService)
            mock_openai = AsyncMock(spec=OpenAIService)

            # Set up mock return values
            mock_openai.generate_embedding.return_value = [0.1, 0.2, 0.3, 0.4, 0.5]
            mock_qdrant.retrieve_chunks.return_value = []
            mock_openai.generate_response.return_value = "This is a test response based on the context."

            # Assign mocks to the service
            rag_service.qdrant_service = mock_qdrant
            rag_service.openai_service = mock_openai

            query_request = QueryRequest(
                query="What is the main theme of the book?",
                max_chunks=5,
                similarity_threshold=0.7,
                temperature=0.3
            )

            # Act
            result = await rag_service.process_query(query_request)

            # Assert
            assert result is not None
            assert result.answer == "This is a test response based on the context."
            assert result.source_chunks == []
            assert 0.0 <= result.confidence <= 1.0
            assert result.query_id.startswith("query_")

            # Verify that the services were called
            mock_openai.generate_embedding.assert_called_once()
            mock_qdrant.retrieve_chunks.assert_called_once()
            mock_openai.generate_response.assert_called_once()


@pytest.mark.asyncio
async def test_query_processing_with_retrieved_chunks():
    """Test RAG pipeline with retrieved chunks affecting the response."""
    # Arrange
    from src.models.retrieved_chunk import RetrievedChunk

    rag_service = RAGService()

    # Mock the services to avoid external dependencies
    with patch.object(QdrantService, '__init__', return_value=None):
        with patch.object(OpenAIService, '__init__', return_value=None):
            # Create mock instances
            mock_qdrant = AsyncMock(spec=QdrantService)
            mock_openai = AsyncMock(spec=OpenAIService)

            # Set up mock return values
            mock_openai.generate_embedding.return_value = [0.5, 0.4, 0.3, 0.2, 0.1]

            # Create mock retrieved chunks
            mock_chunks = [
                RetrievedChunk(
                    id="chunk1",
                    content="The main theme of the book is survival in harsh conditions.",
                    source_title="Survival Guide",
                    page_reference="Chapter 1",
                    similarity_score=0.85
                ),
                RetrievedChunk(
                    id="chunk2",
                    content="The book discusses psychological aspects of survival.",
                    source_title="Survival Guide",
                    page_reference="Chapter 2",
                    similarity_score=0.78
                )
            ]
            mock_qdrant.retrieve_chunks.return_value = mock_chunks
            mock_openai.generate_response.return_value = "The main theme of the book is survival in harsh conditions."

            # Assign mocks to the service
            rag_service.qdrant_service = mock_qdrant
            rag_service.openai_service = mock_openai

            query_request = QueryRequest(
                query="What is the main theme of the book?",
                max_chunks=5,
                similarity_threshold=0.7,
                temperature=0.3
            )

            # Act
            result = await rag_service.process_query(query_request)

            # Assert
            assert result is not None
            assert "survival" in result.answer.lower()
            assert len(result.source_chunks) == 2
            assert all(isinstance(chunk, RetrievedChunk) for chunk in result.source_chunks)
            assert result.confidence > 0.1  # Should be higher with relevant chunks
            assert result.query_id.startswith("query_")

            # Verify that the services were called
            mock_openai.generate_embedding.assert_called_once()
            mock_qdrant.retrieve_chunks.assert_called_once()
            mock_openai.generate_response.assert_called_once()


@pytest.mark.asyncio
async def test_query_validation():
    """Test that query validation works correctly."""
    # Arrange
    rag_service = RAGService()

    # Mock the services to avoid external dependencies
    with patch.object(QdrantService, '__init__', return_value=None):
        with patch.object(OpenAIService, '__init__', return_value=None):
            # Create mock instances
            mock_qdrant = AsyncMock(spec=QdrantService)
            mock_openai = AsyncMock(spec=OpenAIService)

            # Assign mocks to the service
            rag_service.qdrant_service = mock_qdrant
            rag_service.openai_service = mock_openai

            # Test with an invalid query (empty)
            invalid_query_request = QueryRequest(
                query="",  # Empty query should fail validation
                max_chunks=5,
                similarity_threshold=0.7,
                temperature=0.3
            )

            # Act & Assert
            with pytest.raises(Exception):
                await rag_service.process_query(invalid_query_request)