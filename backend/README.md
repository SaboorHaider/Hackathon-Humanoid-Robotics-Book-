# URL to Embeddings Pipeline

This pipeline extracts content from Docusaurus documentation sites, generates embeddings using Cohere, and stores them in Qdrant Cloud for semantic search capabilities.

## Features

- Crawls Docusaurus book URLs to extract clean text content
- Chunks documents with overlap to preserve semantic context
- Generates Cohere embeddings for each text chunk
- Stores embeddings with metadata in Qdrant Cloud
- Uses the deployed URL: https://hackathon-humanoid-robotics-book-one.vercel.app/

## Prerequisites

- Python 3.8+
- UV package manager (optional, pip works too)

## Setup

1. Clone the repository and navigate to the backend directory
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Create a `.env` file with your API keys:
   ```env
   # API Keys and Service URLs
   COHERE_API_KEY=your_cohere_api_key_here
   QDRANT_URL=your_qdrant_cloud_url_here
   QDRANT_API_KEY=your_qdrant_api_key_here

   # Target Configuration
   TARGET_URL=https://hackathon-humanoid-robotics-book-one.vercel.app/

   # Processing Parameters
   CHUNK_SIZE=1000
   CHUNK_OVERLAP=200
   ```

## Usage

Run the complete pipeline:
```bash
python main.py
```

## Configuration

- `CHUNK_SIZE`: Size of text chunks (default: 1000, range: 100-2000)
- `CHUNK_OVERLAP`: Overlap between chunks (default: 200, max: 30% of chunk size)
- `TARGET_URL`: The documentation site to crawl

## Architecture

The system consists of these main functions:

- `get_all_urls`: Extracts all URLs from the deployed documentation site
- `extract_text_from_url`: Fetches and cleans text content from a single URL
- `chunk_text`: Splits text into configurable chunks with overlap
- `embed`: Generates Cohere embeddings for text chunks
- `create_collection`: Creates a Qdrant collection named "rag_embedding"
- `save_chunk_to_qdrant`: Stores embeddings with metadata in Qdrant
- `main`: Orchestrates the entire pipeline execution

## Testing

To test the core functionality without external services:
```bash
python test_functionality.py
```

## Error Handling

The pipeline includes comprehensive error handling:
- Retry mechanisms for API rate limits and network issues
- Graceful degradation when individual URLs fail
- Validation for embedding generation success before storage
- Document metadata preservation

## Functional Requirements Met

✅ FR-001: System crawls public Docusaurus book URLs
✅ FR-002: System cleans HTML to remove non-content elements
✅ FR-003: System chunks text with configurable size and overlap
✅ FR-004: System generates Cohere embeddings for text chunks
✅ FR-005: System stores embeddings in Qdrant Cloud
✅ FR-006: System handles URL access errors gracefully
✅ FR-008: System preserves document metadata
✅ FR-009: System provides configurable parameters
✅ FR-010: System validates embedding generation before storage