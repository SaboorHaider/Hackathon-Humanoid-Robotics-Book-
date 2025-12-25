import pytest
import os
from unittest.mock import patch, MagicMock
from src.config.settings import Settings


def test_settings_loading_from_env():
    """Test that settings are loaded correctly from environment variables."""
    # Mock environment variables
    with patch.dict(os.environ, {
        'OPENAI_API_KEY': 'test-openai-key',
        'QDRANT_URL': 'https://test-qdrant.com',
        'QDRANT_API_KEY': 'test-qdrant-key',
        'QDRANT_COLLECTION_NAME': 'test_collection',
        'OPENAI_MODEL': 'gpt-4-test',
        'TEMPERATURE': '0.5',
        'MAX_TOKENS': '2000',
        'TOP_K': '10',
        'SIMILARITY_THRESHOLD': '0.8'
    }):
        # Create settings instance
        settings = Settings()

        # Assert values are loaded correctly
        assert settings.openai_api_key == 'test-openai-key'
        assert settings.qdrant_url == 'https://test-qdrant.com'
        assert settings.qdrant_api_key == 'test-qdrant-key'
        assert settings.qdrant_collection_name == 'test_collection'
        assert settings.openai_model == 'gpt-4-test'
        assert settings.temperature == 0.5
        assert settings.max_tokens == 2000
        assert settings.top_k == 10
        assert settings.similarity_threshold == 0.8


def test_settings_default_values():
    """Test that settings have correct default values when not provided."""
    # Clear environment variables to test defaults
    with patch.dict(os.environ, {}, clear=True):
        # Temporarily set required variables
        os.environ['OPENAI_API_KEY'] = 'test-key'
        os.environ['QDRANT_URL'] = 'https://test.com'

        settings = Settings()

        # Check default values
        assert settings.openai_model == "gpt-4-turbo"  # Default value
        assert settings.temperature == 0.3  # Default value
        assert settings.max_tokens == 1000  # Default value
        assert settings.top_k == 5  # Default value
        assert settings.similarity_threshold == 0.7  # Default value
        assert settings.app_name == "RAG Agent API"  # Default value


def test_settings_required_fields():
    """Test that required fields raise error when not provided."""
    # Clear environment variables
    with patch.dict(os.environ, {}, clear=True):
        # Should raise an error because required fields are missing
        with pytest.raises(ValueError):
            Settings()


def test_settings_types():
    """Test that settings are converted to correct types."""
    with patch.dict(os.environ, {
        'OPENAI_API_KEY': 'test-key',
        'QDRANT_URL': 'https://test.com',
        'TEMPERATURE': '0.7',
        'MAX_TOKENS': '1500',
        'TOP_K': '7',
        'SIMILARITY_THRESHOLD': '0.6'
    }):
        settings = Settings()

        # Check types are correct
        assert isinstance(settings.temperature, float)
        assert isinstance(settings.max_tokens, int)
        assert isinstance(settings.top_k, int)
        assert isinstance(settings.similarity_threshold, float)