from dataclasses import dataclass
from typing import Dict, List, Optional
from datetime import datetime


@dataclass
class Query:
    """Represents a search request containing text to find similar content in the vector database."""
    text: str
    top_k: int = 5
    min_score: float = 0.3
    filters: Optional[Dict] = None

    def __post_init__(self):
        if not self.text:
            raise ValueError("Query text cannot be empty")
        if self.top_k < 1 or self.top_k > 100:
            raise ValueError("top_k must be between 1 and 100")
        if self.min_score < 0.0 or self.min_score > 1.0:
            raise ValueError("min_score must be between 0.0 and 1.0")


@dataclass
class Metadata:
    """Contains information linking retrieved content back to original source (URL, title, position, etc.)."""
    url: str
    title: str
    chunk_index: int
    content_preview: str
    document_id: str
    start_pos: int
    end_pos: int

    def __post_init__(self):
        if not self.url:
            raise ValueError("URL cannot be empty")
        if not self.title:
            raise ValueError("Title cannot be empty")
        if self.chunk_index < 0:
            raise ValueError("Chunk index must be non-negative")
        if self.start_pos >= self.end_pos:
            raise ValueError("Start position must be less than end position")


@dataclass
class RetrievedChunk:
    """Represents a text segment retrieved from the vector database with associated metadata."""
    id: str
    content: str
    score: float
    metadata: Metadata
    vector_id: str

    def __post_init__(self):
        if not self.content:
            raise ValueError("Content cannot be empty")
        if self.score < 0.0 or self.score > 1.0:
            raise ValueError("Score must be between 0.0 and 1.0")


@dataclass
class RetrievalResult:
    """Represents the complete output of a retrieval operation including chunks and metadata."""
    query: Query
    chunks: List[RetrievedChunk]
    execution_time: float
    total_results: int
    status: str

    def __post_init__(self):
        if self.execution_time < 0:
            raise ValueError("Execution time must be non-negative")


@dataclass
class ValidationReport:
    """Represents the results of pipeline validation tests."""
    test_name: str
    passed: bool
    execution_time: float
    details: Dict
    timestamp: datetime

    def __post_init__(self):
        if not self.test_name:
            raise ValueError("Test name cannot be empty")
        if self.execution_time < 0:
            raise ValueError("Execution time must be non-negative")