import pytest
import os
from unittest.mock import patch


@pytest.fixture(autouse=True)
def mock_env_vars():
    """Mock environment variables for testing."""
    with patch.dict(os.environ, {
        'QDRANT_URL': 'https://test-qdrant.com',
        'QDRANT_API_KEY': 'test-api-key',
        'COHERE_API_KEY': 'test-cohere-key',
        'COLLECTION_NAME': 'test_collection'
    }):
        yield