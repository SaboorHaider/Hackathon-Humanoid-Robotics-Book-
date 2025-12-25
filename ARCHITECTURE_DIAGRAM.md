# Humanoid Robotics RAG System - Architecture

## High-Level Architecture

```
Internet Users
     │
     ▼
┌─────────────────┐
│   Frontend      │
│   Interface     │
│  (Docusaurus)   │
└─────────────────┘
         │ API Calls
         ▼
┌─────────────────┐    ┌─────────────────┐
│   Backend API   │    │   Vector DB     │
│   (FastAPI)     │    │  (Qdrant Cloud) │
│                 │    │                 │
│ • RAG Service   │    │ • Embeddings    │
│ • OpenAI Gen.   │    │ • Metadata      │
│ • Cohere Embed. │    │ • Similarity    │
│ • Qdrant Client │    │ • Search        │
└─────────────────┘    └─────────────────┘
         │                       │
         │ Documents/Queries     │ Results
         ▼                       ▼
┌─────────────────┐    ┌─────────────────┐
│  Processing     │    │   External      │
│  Pipeline       │    │   Services      │
│                 │    │                 │
│ • URL Crawling  │    │ • OpenAI API    │
│ • Text Extract  │    │ • Cohere API    │
│ • Chunking      │    │ • Qdrant API    │
│ • Storage       │    │                 │
└─────────────────┘    └─────────────────┘
```

## Data Flow

### 1. Indexing Pipeline
```
Docusaurus Site → Crawler → Text Extractor → Chunker → Cohere Embedding → Qdrant Storage
```

### 2. Query Pipeline
```
User Query → Cohere Embedding → Qdrant Search → Retrieved Context → OpenAI Generation → Response
```

## Component Details

### Frontend Layer
- **Docusaurus Documentation Site**: Hosts the humanoid robotics book
- **RAG Chatbot**: Interactive component for asking questions
- **API Integration**: Connects to backend services

### Backend Services
- **FastAPI Application**: Main web service
- **RAG Service**: Orchestrates retrieval and generation
- **OpenAI Service**: Generates responses using GPT-4
- **Qdrant Service**: Manages vector database operations
- **Cohere Service**: Generates embeddings for search

### Data Layer
- **Qdrant Cloud**: Vector database for similarity search
- **Document Collection**: 768-dim embeddings with metadata
- **Metadata Store**: URLs, titles, content previews

## Technology Stack

┌─────────────────────────────────────────────────────────┐
│                    Frontend                             │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐    │
│  │  Docusaurus │  │   React     │  │   RAG       │    │
│  │  (Docs)     │  │   (UI)      │  │   Chatbot   │    │
│  └─────────────┘  └─────────────┘  └─────────────┘    │
└─────────────────────────────────────────────────────────┘
                                │
                                ▼
┌─────────────────────────────────────────────────────────┐
│                    Backend API                          │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐    │
│  │   FastAPI   │  │   RAG       │  │   Health    │    │
│  │   Server    │  │   Service   │  │   Checks    │    │
│  └─────────────┘  └─────────────┘  └─────────────┘    │
└─────────────────────────────────────────────────────────┘
                                │
        ┌───────────────────────┼────────────────────────┐
        │                       │                        │
┌───────▼────────┐    ┌────────▼────────┐    ┌─────────▼────────┐
│   OpenAI API   │    │   Cohere API    │    │   Qdrant Cloud   │
│ (Response Gen) │    │ (Embeddings)    │    │ (Vector Search)  │
└────────────────┘    └─────────────────┘    └──────────────────┘
```

## Current Status

### ✅ Working Components
- [x] Document crawling and indexing pipeline
- [x] Cohere embedding generation and storage
- [x] Qdrant vector database with 24 documents
- [x] Similarity search functionality
- [x] Backend API endpoints
- [x] Health and validation checks

### ⚠️ Pending Components
- [ ] OpenAI API key for response generation
- [ ] Frontend-backend integration
- [ ] Production deployment

## Deployment Architecture

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   Production    │    │   Production    │    │   Production    │
│   Frontend      │    │   Backend       │    │   Services      │
│   (Vercel)      │    │   (Railway/     │    │   (Qdrant/      │
│                 │    │   Render)       │    │   Cohere/       │
│ • Docusaurus    │    │ • FastAPI       │    │   OpenAI)       │
│ • RAG Chatbot   │    │ • RAG Service   │    │                 │
└─────────────────┘    └─────────────────┘    └─────────────────┘
         │                       │                        │
         └───────────────────────┼────────────────────────┘
                                 ▼
                    ┌─────────────────────────┐
                    │    Production Data      │
                    │    (Vector Database)    │
                    │                         │
                    │ • 24+ Humanoid Robotics │
                    │   Documentation Chunks  │
                    │ • Cohere Embeddings     │
                    │ • Metadata & Sources    │
                    └─────────────────────────┘
```