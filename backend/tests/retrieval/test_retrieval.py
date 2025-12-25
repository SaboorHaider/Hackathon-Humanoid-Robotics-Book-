import pytest
from unittest.mock import Mock, patch
from retrieval.models import Query
from retrieval.main import retrieve


class TestRetrieve:
    """Test cases for the retrieval functionality."""

    def test_query_validation(self):
        """Test that query validation works correctly."""
        with pytest.raises(ValueError):
            Query(text="", top_k=5, min_score=0.3)  # Empty text should raise error

        with pytest.raises(ValueError):
            Query(text="test", top_k=0, min_score=0.3)  # top_k < 1 should raise error

        with pytest.raises(ValueError):
            Query(text="test", top_k=5, min_score=1.5)  # min_score > 1.0 should raise error

    @patch('retrieval.main.Config')
    @patch('retrieval.main.QdrantClientWrapper')
    @patch('cohere.Client')
    def test_retrieve_with_valid_query(self, mock_cohere_client, mock_qdrant_client, mock_config):
        """Test retrieval with a valid query."""
        # Mock configuration validation
        mock_config.validate.return_value = None

        # Mock Cohere client
        mock_cohere_instance = Mock()
        mock_cohere_client.return_value = mock_cohere_instance
        mock_cohere_instance.embed.return_value = Mock()
        mock_cohere_instance.embed.return_value.embeddings = [[0.1, 0.2, 0.3]]

        # Mock Qdrant client
        mock_qdrant_instance = Mock()
        mock_qdrant_client.return_value = mock_qdrant_instance
        mock_qdrant_instance.retrieve_chunks.return_value = []

        # Call the retrieve function
        result = retrieve("test query", top_k=3, min_score=0.5)

        # Assertions
        assert result == []
        mock_cohere_instance.embed.assert_called_once()
        mock_qdrant_instance.retrieve_chunks.assert_called_once()