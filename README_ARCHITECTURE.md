# Humanoid Robotics RAG System - Architecture & Documentation

## Overview
This project implements a Retrieval-Augmented Generation (RAG) system for the Humanoid Robotics documentation, allowing users to ask questions about humanoid robotics concepts and receive AI-powered answers based on the book content.

## Architecture Diagram

```
┌─────────────────┐    ┌──────────────────┐    ┌─────────────────┐
│   Frontend      │    │   Backend API    │    │  Vector DB      │
│   (React/Docus) │───▶│   (FastAPI)      │───▶│  (Qdrant Cloud) │
│                 │    │                  │    │                 │
│ - User queries  │    │ - RAG Service    │    │ - Document      │
│ - Text selection│    │ - Cohere embed.  │    │   embeddings    │
│ - Answer display│    │ - OpenAI gen.    │    │ - Metadata      │
└─────────────────┘    │ - Qdrant client  │    │   storage       │
                       └──────────────────┘    └─────────────────┘
                                │
                                ▼
                       ┌──────────────────┐
                       │   Processing     │
                       │   Pipeline       │
                       │                  │
                       │ - URL crawling   │
                       │ - Text extraction│
                       │ - Chunking       │
                       │ - Cohere embed.  │
                       └──────────────────┘
```

## System Components

### 1. Backend API (FastAPI)
- **Main API**: `/api/v1/ask`, `/api/v1/query` endpoints
- **Health checks**: `/health`, `/api/v1/health/rag`
- **Configuration**: `/api/v1/config`
- **RAG Service**: Coordinates retrieval and generation
- **OpenAI Service**: Handles response generation (requires valid API key)
- **Qdrant Service**: Manages vector database operations

### 2. Data Pipeline
- **Crawling**: Extracts content from Docusaurus documentation site
- **Text Processing**: Cleans HTML, removes non-content elements
- **Chunking**: Splits documents with configurable size and overlap
- **Embedding**: Uses Cohere API to generate 768-dim embeddings
- **Storage**: Stores vectors + metadata in Qdrant Cloud

### 3. Vector Database (Qdrant Cloud)
- **Collection**: `rag_embedding` with 768-dim vectors
- **Distance**: Cosine similarity
- **Metadata**: URL, title, content, source information
- **Current state**: 24 documents already processed

### 4. Frontend Integration
- **RAG Chatbot**: Component for querying the backend
- **API Integration**: Connects to backend endpoints

## Technology Stack

| Component | Technology | Purpose |
|-----------|------------|---------|
| Backend | FastAPI | Web framework |
| Embeddings | Cohere API | Vector generation |
| Vector DB | Qdrant Cloud | Similarity search |
| Generation | OpenAI API | Response generation |
| Frontend | React/Docusaurus | User interface |
| Pipeline | Python requests, BeautifulSoup | Content extraction |

## API Endpoints

### Core Endpoints
- `GET /health` - System health check
- `POST /api/v1/ask` - Ask question to RAG agent
- `POST /api/v1/query` - Query endpoint with context
- `POST /api/v1/validate-query` - Query validation
- `GET/POST /api/v1/config` - Configuration management
- `GET /api/v1/health/rag` - RAG-specific health check

### Request/Response Models
- **QueryRequest**: Contains query text, context, page URL, metadata
- **QueryResponse**: Contains response text, sources, confidence, timestamp

## Configuration

### Environment Variables
```env
# API Keys and Service URLs
COHERE_API_KEY=your_cohere_api_key_here
QDRANT_URL=your_qdrant_cloud_url_here
QDRANT_API_KEY=your_qdrant_api_key_here
OPENAI_API_KEY=your_openai_api_key_here

# Target Configuration
TARGET_URL=https://hackathon-humanoid-robotics-book-one.vercel.app/

# Processing Parameters
CHUNK_SIZE=1000
CHUNK_OVERLAP=200
```

### Default Settings
- **OpenAI Model**: gpt-4-turbo
- **Temperature**: 0.3
- **Max Tokens**: 1000
- **Top K**: 5
- **Similarity Threshold**: 0.7
- **Qdrant Collection**: book_chunks

## Current State

### ✅ Working Components
- [x] URL crawling and content extraction pipeline
- [x] Text cleaning and chunking functionality
- [x] Cohere embedding generation
- [x] Qdrant vector storage (24 documents)
- [x] Vector similarity search
- [x] Backend API endpoints
- [x] Health checks and validation

### ⚠️ Known Issues
- [ ] OpenAI API key required for response generation (currently using dummy key)
- [ ] Character encoding issues with special characters in content display
- [ ] Requires valid API keys for full functionality

### 📋 Functional Requirements Met
- [x] FR-001: System crawls public Docusaurus book URLs
- [x] FR-002: System cleans HTML to remove non-content elements
- [x] FR-003: System chunks text with configurable size and overlap
- [x] FR-004: System generates Cohere embeddings for text chunks
- [x] FR-005: System stores embeddings in Qdrant Cloud
- [x] FR-006: System handles URL access errors gracefully
- [x] FR-008: System preserves document metadata
- [x] FR-009: System provides configurable parameters
- [x] FR-010: System validates embedding generation before storage

## Deployment

### Backend Deployment Options
- **Railway**: Container-based deployment
- **Render**: Cloud platform deployment
- **Heroku**: Platform-as-a-Service

### Frontend Integration
- Update API URL to point to deployed backend
- Ensure CORS configuration allows frontend domain

## Testing & Validation

### Pipeline Validation
- Basic retrieval tests: ✅ PASSED
- Metadata mapping tests: ✅ PASSED
- Performance tests: ✅ PASSED
- Stability tests: ✅ PASSED

### Test Commands
```bash
# Validate retrieval pipeline
cd backend && python -m retrieval.main --validate

# Test retrieval
cd backend && python -m retrieval.main --query "humanoid robot navigation"

# API health check
curl http://localhost:8001/health
```

## Development Setup

### Backend
```bash
cd backend
pip install -r requirements.txt
# Add valid API keys to .env
python -m uvicorn main:app --host 0.0.0.0 --port 8000
```

### Frontend
```bash
cd frontend_book
npm install
npm start
```

## Next Steps

1. **Production Deployment**: Deploy backend to Railway/Render
2. **API Key Integration**: Add valid OpenAI API key for full functionality
3. **Frontend Update**: Update API URL to deployed backend
4. **Final Demo**: Prepare complete end-to-end demo
5. **Documentation**: Complete user guides and API documentation

## Error Handling

The system includes comprehensive error handling:
- Retry mechanisms for API rate limits and network issues
- Graceful degradation when individual URLs fail
- Validation for embedding generation success before storage
- Document metadata preservation
- Character encoding handling for special characters