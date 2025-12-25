# Research Summary: URL → Embeddings → Vector DB

**Feature**: 4-url-embeddings-pipeline
**Date**: 2025-12-24
**Status**: Completed

## Decision: Dependency Versions and Installation

**Rationale**: Selected stable, compatible versions for all required libraries that work well with Python 3.8+ and support the target functionality.

**Alternatives Considered**:
- Different versions of each library based on compatibility and features
- Alternative libraries for web scraping and embedding generation

**Final Selection**:
- `cohere==4.0.5` - Latest stable version with good Python support
- `qdrant-client==1.8.0` - Latest stable version with async support
- `requests==2.31.0` - Standard for HTTP requests
- `beautifulsoup4==4.12.2` - Best for HTML parsing
- `python-dotenv==1.0.0` - For environment variable management

## Decision: URL Extraction Strategy

**Rationale**: The most reliable approach for extracting all URLs from a Docusaurus site is to check for a sitemap.xml file first, then implement a web crawler as a fallback.

**Alternatives Considered**:
- Sitemap.xml parsing (most reliable if available)
- Web crawling with breadth-first search
- Manual URL list maintenance
- Navigation menu parsing

**Final Approach**:
- First attempt to parse sitemap.xml from `https://hackathon-humanoid-robotics-book-one.vercel.app/sitemap.xml`
- If sitemap is unavailable, implement a limited web crawler that follows internal links up to a certain depth
- Use robots.txt compliance for respectful crawling

## Decision: Text Extraction from Docusaurus Pages

**Rationale**: Docusaurus sites have a consistent structure with content in specific containers. Using CSS selectors targeting these containers provides clean content extraction.

**Alternatives Considered**:
- Generic HTML tag stripping
- Custom parsing based on DOM structure
- Using specialized libraries like `newspaper3k` or `readability`

**Final Approach**:
- Target CSS selectors: `.theme-doc-markdown` and `[role="main"]` for Docusaurus content
- Remove navigation, headers, footers, and sidebar elements
- Preserve text formatting while removing HTML structure
- Handle code blocks and special formatting appropriately

## Decision: Cohere Embedding Parameters

**Rationale**: Cohere's embed-multilingual-v2.0 model provides good performance for technical documentation with appropriate vector dimensions.

**Alternatives Considered**:
- embed-english-v2.0 (English only)
- embed-multilingual-v2.0 (supports multiple languages)
- Different embedding dimensions
- Other embedding models

**Final Selection**:
- Model: `embed-multilingual-v2.0` (supports technical content in multiple languages)
- Input type: `search_document` for document embeddings
- Vector dimensions: 768 (standard for this model)
- Rate limits: 5 requests/second, 1000 requests/day (free tier)

## Decision: Qdrant Collection Configuration

**Rationale**: Proper vector dimensions and metadata schema ensure efficient storage and retrieval of embeddings.

**Alternatives Considered**:
- Different vector dimensions based on embedding model
- Various metadata schemas for document tracking
- Different distance metrics (cosine, euclidean, dot)

**Final Configuration**:
- Vector dimension: 768 (matching Cohere embedding size)
- Distance metric: cosine (optimal for semantic similarity)
- Metadata schema: {url, title, content_preview, chunk_index}
- Collection name: `rag_embedding` as specified

## Decision: Error Handling Strategy

**Rationale**: Comprehensive error handling ensures pipeline robustness and provides useful feedback for debugging.

**Alternatives Considered**:
- Different retry strategies (exponential backoff, fixed delays)
- Various logging approaches
- Different error recovery mechanisms

**Final Approach**:
- Retry with exponential backoff for API calls
- Comprehensive logging at each pipeline stage
- Graceful degradation when individual URLs fail
- Checkpoint system to resume from failures