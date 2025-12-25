# Implementation Plan: URL → Embeddings → Vector DB

**Feature**: 4-url-embeddings-pipeline
**Created**: 2025-12-24
**Status**: Draft
**Author**: Claude

## Technical Context

This implementation will create a single-file Python application that:
- Crawls Docusaurus book URLs to extract clean text content
- Chunks documents with overlap to preserve semantic context
- Generates Cohere embeddings for each text chunk
- Stores embeddings with metadata in Qdrant Cloud
- Uses the deployed URL: https://hackathon-humanoid-robotics-book-one.vercel.app/

### Architecture Overview

The system will be implemented as a single `main.py` file with the following functions:
- `get_all_urls`: Extracts all URLs from the deployed documentation site
- `extract_text_from_url`: Fetches and cleans text content from a single URL
- `chunk_text`: Splits text into configurable chunks with overlap
- `embed`: Generates Cohere embeddings for text chunks
- `create_collection`: Creates a Qdrant collection named "rag_embedding"
- `save_chunk_to_qdrant`: Stores embeddings with metadata in Qdrant
- `main`: Orchestrates the entire pipeline execution

### Technology Stack
- **Backend**: Python 3.8+
- **Package Manager**: UV (for fast dependency management)
- **Embeddings**: Cohere API
- **Vector DB**: Qdrant Cloud
- **Web Scraping**: requests/beautifulsoup4
- **Text Processing**: Built-in Python libraries

### Dependencies (NEEDS CLARIFICATION: specific versions to be determined)

## Constitution Check

### I. Accuracy via Specs ✅
- All functionality will adhere to the defined feature specification
- Each function will have clear input/output contracts
- Implementation will match the defined functional requirements

### II. Clarity for Dev Audience ✅
- Functions will have clear docstrings and type hints
- Error handling will provide informative messages
- Configuration will be easily adjustable

### III. Hands-on, Reproducible ✅
- Environment setup will be documented in quickstart guide
- All external dependencies will be specified
- Pipeline will be executable with a single command

### IV. AI-First Workflow ✅
- Implementation will leverage AI tools for code generation
- Will follow best practices for AI-assisted development

### V. Production-Ready from Day One ✅
- Error handling for network failures, API limits, etc.
- Configuration for different environments
- Logging for monitoring and debugging

### VI. Open Source Best Practices ✅
- Clean, well-documented code suitable for public repository
- Proper environment variable handling for API keys
- Standard Python project structure

## Implementation Gates

### Gate 1: Technical Feasibility ✅
- Python can handle web scraping, text processing, and API calls
- Cohere and Qdrant have Python SDKs available
- Single-file architecture is feasible for this scope

### Gate 2: Resource Constraints ✅
- Free tier services (Qdrant Cloud, Cohere tier) support this use case
- No excessive memory or compute requirements
- Appropriate for hackathon/prototype scope

### Gate 3: Security & Compliance ✅
- API keys will be handled via environment variables
- No sensitive data will be stored
- Follows best practices for external API integration

## Phase 0: Research & Unknowns Resolution

### Research Tasks

#### 1. Dependency Versions and Installation
**Unknown**: Specific versions for Cohere, Qdrant, and web scraping libraries
- Research current stable versions
- Check compatibility with Python 3.8+
- Document installation via UV package manager

#### 2. URL Extraction Strategy
**Unknown**: How to extract all URLs from the deployed Docusaurus site
- Research Docusaurus sitemap.xml availability
- Investigate site structure and navigation patterns
- Determine best approach for URL discovery

#### 3. Text Extraction from Docusaurus Pages
**Unknown**: Optimal selectors for extracting content from Docusaurus pages
- Research common HTML structure of Docusaurus sites
- Identify content vs. navigation elements
- Determine cleaning strategy for extracted text

#### 4. Cohere Embedding Parameters
**Unknown**: Optimal parameters for text embedding (model choice, dimensions, etc.)
- Research Cohere's available embedding models
- Determine optimal chunk size for embeddings
- Check rate limits and cost considerations

#### 5. Qdrant Collection Configuration
**Unknown**: Optimal vector dimensions and collection settings for text embeddings
- Research vector dimensions for Cohere embeddings
- Determine metadata schema for document tracking
- Check Qdrant Cloud limitations and best practices

## Phase 1: Data Model & Contracts

### Data Model

#### Document Entity
- `url`: Original source URL
- `title`: Page title extracted from HTML
- `content`: Clean text content
- `created_at`: Timestamp of extraction

#### TextChunk Entity
- `id`: Unique identifier for the chunk
- `document_id`: Reference to parent document
- `content`: Chunked text content
- `start_pos`: Start position in original document
- `end_pos`: End position in original document

#### Embedding Entity
- `chunk_id`: Reference to text chunk
- `vector`: Embedding vector (from Cohere)
- `metadata`: Associated document metadata (URL, title, etc.)

### API Contract (Internal Functions)

#### `get_all_urls(base_url: str) -> List[str]`
- **Purpose**: Extract all crawlable URLs from the documentation site
- **Input**: Base URL of the deployed documentation
- **Output**: List of all page URLs to be processed
- **Error Handling**: Network errors, invalid URLs

#### `extract_text_from_url(url: str) -> Tuple[str, str]`
- **Purpose**: Fetch and extract clean text content from a URL
- **Input**: URL to extract content from
- **Output**: Tuple of (page_title, clean_text_content)
- **Error Handling**: HTTP errors, parsing failures

#### `chunk_text(text: str, chunk_size: int = 1000, overlap: int = 200) -> List[Dict]`
- **Purpose**: Split text into overlapping chunks
- **Input**: Text content, chunk size, overlap size
- **Output**: List of chunk dictionaries with content and position info
- **Error Handling**: Empty text, invalid parameters

#### `embed(text_chunks: List[str]) -> List[List[float]]`
- **Purpose**: Generate embeddings for text chunks
- **Input**: List of text chunks to embed
- **Output**: List of embedding vectors
- **Error Handling**: API errors, rate limits, invalid input

#### `create_collection(collection_name: str) -> bool`
- **Purpose**: Initialize Qdrant collection for embeddings
- **Input**: Name of collection to create
- **Output**: Success status
- **Error Handling**: Collection creation failures

#### `save_chunk_to_qdrant(chunk_data: Dict, embedding: List[float]) -> bool`
- **Purpose**: Store a text chunk with its embedding in Qdrant
- **Input**: Chunk data and corresponding embedding vector
- **Output**: Success status
- **Error Handling**: Storage failures, connection issues

#### `main() -> None`
- **Purpose**: Orchestrates the entire pipeline
- **Input**: None (uses configuration from environment)
- **Output**: None (executes the full pipeline)
- **Error Handling**: Comprehensive error handling for all phases

## Phase 2: Implementation Strategy

### Implementation Steps

1. **Setup Project Structure**
   - Create backend directory
   - Initialize with UV package manager
   - Add requirements.txt with necessary dependencies

2. **Implement URL Extraction**
   - Create `get_all_urls` function
   - Handle sitemap parsing or site crawling
   - Validate URL format and accessibility

3. **Implement Text Extraction**
   - Create `extract_text_from_url` function
   - Use appropriate HTML parsing techniques
   - Clean and extract relevant content only

4. **Implement Text Chunking**
   - Create `chunk_text` function
   - Implement overlap logic
   - Preserve semantic context across chunks

5. **Implement Embedding Generation**
   - Create `embed` function
   - Integrate with Cohere API
   - Handle rate limiting and errors

6. **Implement Qdrant Integration**
   - Create `create_collection` function
   - Create `save_chunk_to_qdrant` function
   - Handle vector storage and metadata

7. **Create Main Pipeline**
   - Implement `main` function
   - Orchestrate all components
   - Add comprehensive error handling and logging

8. **Testing and Validation**
   - Test with the provided URL
   - Validate embedding storage in Qdrant
   - Verify pipeline reproducibility

### Configuration Management

- Environment variables for API keys and service URLs
- Configuration parameters for chunk size, overlap, and other settings
- Logging configuration for monitoring pipeline progress

## Risk Analysis

### Technical Risks
1. **API Rate Limits**: Cohere and Qdrant API limitations may slow processing
   - Mitigation: Implement retry logic and rate limiting

2. **Large Document Processing**: Very large documents may cause memory issues
   - Mitigation: Process documents in streaming fashion or with memory limits

3. **URL Structure Changes**: Changes to the target site structure may break scraping
   - Mitigation: Build robust selectors with fallback options

### Operational Risks
1. **Service Availability**: External services (Cohere, Qdrant) may be unavailable
   - Mitigation: Implement comprehensive error handling and retry mechanisms

2. **Data Consistency**: Incomplete processing may lead to inconsistent state
   - Mitigation: Implement checkpointing and resume capability

## Success Criteria Verification

Each functional requirement from the spec will be verified:
- ✅ FR-001: System crawls public Docusaurus book URLs
- ✅ FR-002: System cleans HTML to remove non-content elements
- ✅ FR-003: System chunks text with configurable size and overlap
- ✅ FR-004: System generates Cohere embeddings for text chunks
- ✅ FR-005: System stores embeddings in Qdrant Cloud
- ✅ FR-006: System handles URL access errors gracefully
- ✅ FR-007: System supports incremental updates (future enhancement)
- ✅ FR-008: System preserves document metadata
- ✅ FR-009: System provides configurable parameters
- ✅ FR-010: System validates embedding generation before storage