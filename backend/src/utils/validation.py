"""
Validation utilities for the RAG agent application
"""
import re
from typing import Any, List
from pydantic import ValidationError


def validate_query_length(query: str, min_length: int = 1, max_length: int = 1000) -> bool:
    """
    Validate the length of a query string.

    Args:
        query: Query string to validate
        min_length: Minimum allowed length
        max_length: Maximum allowed length

    Returns:
        True if valid, False otherwise
    """
    if not query:
        return False
    return min_length <= len(query) <= max_length


def validate_similarity_score(score: float, min_score: float = 0.0, max_score: float = 1.0) -> bool:
    """
    Validate a similarity score.

    Args:
        score: Score to validate
        min_score: Minimum allowed score
        max_score: Maximum allowed score

    Returns:
        True if valid, False otherwise
    """
    return min_score <= score <= max_score


def validate_chunk_count(count: int, min_count: int = 1, max_count: int = 10) -> bool:
    """
    Validate the number of chunks.

    Args:
        count: Number of chunks to validate
        min_count: Minimum allowed count
        max_count: Maximum allowed count

    Returns:
        True if valid, False otherwise
    """
    return min_count <= count <= max_count


def validate_temperature(temperature: float, min_temp: float = 0.0, max_temp: float = 2.0) -> bool:
    """
    Validate a temperature parameter.

    Args:
        temperature: Temperature value to validate
        min_temp: Minimum allowed temperature
        max_temp: Maximum allowed temperature

    Returns:
        True if valid, False otherwise
    """
    return min_temp <= temperature <= max_temp


def validate_max_tokens(tokens: int, min_tokens: int = 1, max_tokens: int = 4096) -> bool:
    """
    Validate the maximum tokens parameter.

    Args:
        tokens: Number of tokens to validate
        min_tokens: Minimum allowed tokens
        max_tokens: Maximum allowed tokens

    Returns:
        True if valid, False otherwise
    """
    return min_tokens <= tokens <= max_tokens


def is_valid_json(text: str) -> bool:
    """
    Check if a string is valid JSON.

    Args:
        text: String to validate

    Returns:
        True if valid JSON, False otherwise
    """
    try:
        import json
        json.loads(text)
        return True
    except (ValueError, TypeError):
        return False


def sanitize_input(text: str) -> str:
    """
    Sanitize input text by removing potentially harmful characters.

    Args:
        text: Text to sanitize

    Returns:
        Sanitized text
    """
    # Remove potentially dangerous characters
    sanitized = re.sub(r'[<>"\']', '', text)
    return sanitized.strip()