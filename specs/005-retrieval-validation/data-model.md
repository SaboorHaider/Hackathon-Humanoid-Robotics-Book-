# Data Model: Retrieval & Pipeline Validation

## Entities

### Query
Represents a search request containing text to find similar content in the vector database.

**Fields**:
- `text`: string - The search query text
- `top_k`: integer - Number of results to return (default: 5)
- `min_score`: float - Minimum similarity threshold (default: 0.3)
- `filters`: dict - Optional filters for metadata-based search

**Validation Rules**:
- `text` must not be empty
- `top_k` must be between 1 and 100
- `min_score` must be between 0.0 and 1.0

### RetrievedChunk
Represents a text segment retrieved from the vector database with associated metadata.

**Fields**:
- `id`: string - Unique identifier for the chunk
- `content`: string - The text content of the chunk
- `score`: float - Similarity score (0.0 to 1.0)
- `metadata`: dict - Associated metadata (URL, title, etc.)
- `vector_id`: string - Original vector ID in Qdrant

**Validation Rules**:
- `content` must not be empty
- `score` must be between 0.0 and 1.0
- `metadata` must contain required fields (url, title)

### Metadata
Contains information linking retrieved content back to original source (URL, title, position, etc.).

**Fields**:
- `url`: string - Original source URL
- `title`: string - Document title
- `chunk_index`: integer - Position of chunk in original document
- `content_preview`: string - First 200 characters of content
- `document_id`: string - ID of the original document
- `start_pos`: integer - Start position in original document
- `end_pos`: integer - End position in original document

**Validation Rules**:
- `url` must be a valid URL
- `title` must not be empty
- `chunk_index` must be non-negative
- `start_pos` must be less than `end_pos`

### RetrievalResult
Represents the complete output of a retrieval operation including chunks and metadata.

**Fields**:
- `query`: Query - The original query that was executed
- `chunks`: List[RetrievedChunk] - List of retrieved chunks
- `execution_time`: float - Time taken to execute the query in seconds
- `total_results`: integer - Total number of results found
- `status`: string - Status of the retrieval operation (success, error, timeout)

**Validation Rules**:
- `chunks` must be a list of RetrievedChunk objects
- `execution_time` must be non-negative
- `total_results` must match the length of `chunks`

### ValidationReport
Represents the results of pipeline validation tests.

**Fields**:
- `test_name`: string - Name of the validation test
- `passed`: boolean - Whether the test passed
- `execution_time`: float - Time taken to execute the test
- `details`: dict - Additional details about the test result
- `timestamp`: datetime - When the test was executed

**Validation Rules**:
- `test_name` must not be empty
- `execution_time` must be non-negative

## Relationships

- A `Query` generates one `RetrievalResult`
- A `RetrievalResult` contains multiple `RetrievedChunk` objects
- Each `RetrievedChunk` has associated `Metadata`
- Multiple `ValidationReport` objects can be generated during pipeline validation