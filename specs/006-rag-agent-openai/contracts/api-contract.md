# OpenAPI Contract: RAG Agent API

## API: `/ask`
**Method**: POST
**Description**: Submit a question to the RAG agent to get an answer based on book content

### Request
**Content-Type**: `application/json`

**Schema**:
```json
{
  "type": "object",
  "properties": {
    "query": {
      "type": "string",
      "description": "The user's question about the book content",
      "example": "What is the main theme of the book?"
    },
    "max_chunks": {
      "type": "integer",
      "description": "Maximum number of chunks to retrieve",
      "default": 5,
      "minimum": 1,
      "maximum": 10,
      "example": 5
    },
    "similarity_threshold": {
      "type": "number",
      "description": "Minimum similarity score for retrieved chunks",
      "default": 0.7,
      "minimum": 0.0,
      "maximum": 1.0,
      "example": 0.7
    },
    "temperature": {
      "type": "number",
      "description": "Temperature parameter for the OpenAI response",
      "default": 0.3,
      "minimum": 0.0,
      "maximum": 2.0,
      "example": 0.3
    }
  },
  "required": ["query"]
}
```

### Response 200
**Content-Type**: `application/json`

**Schema**:
```json
{
  "type": "object",
  "properties": {
    "answer": {
      "type": "string",
      "description": "The AI-generated answer to the user's query",
      "example": "The main theme of the book is the exploration of human nature in extreme circumstances."
    },
    "source_chunks": {
      "type": "array",
      "items": {
        "type": "object",
        "properties": {
          "id": {
            "type": "string",
            "description": "Unique identifier for the chunk",
            "example": "chunk_001"
          },
          "content": {
            "type": "string",
            "description": "The text content of the chunk",
            "example": "Chapter 3 discusses the psychological aspects of survival in extreme environments..."
          },
          "source_title": {
            "type": "string",
            "description": "Title of the source document",
            "example": "Survival Psychology"
          },
          "page_reference": {
            "type": "string",
            "description": "Page or chapter reference in the source",
            "example": "Chapter 3, Page 45"
          },
          "similarity_score": {
            "type": "number",
            "description": "Similarity score to the user's query",
            "minimum": 0.0,
            "maximum": 1.0,
            "example": 0.85
          }
        },
        "required": ["id", "content", "source_title", "page_reference", "similarity_score"]
      },
      "description": "List of chunks that were used to generate the answer"
    },
    "confidence": {
      "type": "number",
      "description": "Confidence score of the response",
      "minimum": 0.0,
      "maximum": 1.0,
      "example": 0.92
    },
    "query_id": {
      "type": "string",
      "description": "ID linking this response to the original query",
      "example": "query_12345"
    }
  },
  "required": ["answer", "source_chunks", "confidence", "query_id"]
}
```

## API: `/health`
**Method**: GET
**Description**: Health check endpoint to verify the service is running

### Response 200
**Content-Type**: `application/json`

**Schema**:
```json
{
  "type": "object",
  "properties": {
    "status": {
      "type": "string",
      "description": "Service status",
      "enum": ["healthy"],
      "example": "healthy"
    },
    "timestamp": {
      "type": "string",
      "format": "date-time",
      "description": "Timestamp of the health check",
      "example": "2025-12-25T10:30:00Z"
    }
  },
  "required": ["status", "timestamp"]
}
```

## Error Responses

### 400 Bad Request
**Description**: Invalid request parameters

**Schema**:
```json
{
  "type": "object",
  "properties": {
    "error": {
      "type": "string",
      "description": "Error message explaining the issue",
      "example": "Query must be between 1 and 1000 characters"
    },
    "code": {
      "type": "string",
      "description": "Error code",
      "example": "INVALID_INPUT"
    }
  },
  "required": ["error", "code"]
}
```

### 500 Internal Server Error
**Description**: Server-side error occurred

**Schema**:
```json
{
  "type": "object",
  "properties": {
    "error": {
      "type": "string",
      "description": "Error message explaining the issue",
      "example": "Failed to retrieve chunks from vector database"
    },
    "code": {
      "type": "string",
      "description": "Error code",
      "example": "INTERNAL_ERROR"
    }
  },
  "required": ["error", "code"]
}