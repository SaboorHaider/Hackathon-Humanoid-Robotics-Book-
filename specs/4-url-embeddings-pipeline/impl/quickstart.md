# Quickstart Guide: URL → Embeddings → Vector DB Pipeline

**Feature**: 4-url-embeddings-pipeline
**Date**: 2025-12-24

## Prerequisites

- Python 3.8 or higher
- UV package manager
- Cohere API key
- Qdrant Cloud API key and URL

## Setup

### 1. Clone and Navigate to Project
```bash
# Clone your repository (if applicable)
cd your-project-directory
```

### 2. Create Backend Directory
```bash
mkdir backend
cd backend
```

### 3. Initialize Project with UV
```bash
# Create virtual environment
uv venv

# Activate virtual environment
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
```

### 4. Create requirements.txt
```txt
cohere==4.0.5
qdrant-client==1.8.0
requests==2.31.0
beautifulsoup4==4.12.2
python-dotenv==1.0.0
```

### 5. Install Dependencies
```bash
uv pip install -r requirements.txt
```

## Environment Configuration

Create a `.env` file in the backend directory:

```env
COHERE_API_KEY=your_cohere_api_key_here
QDRANT_URL=your_qdrant_cloud_url_here
QDRANT_API_KEY=your_qdrant_api_key_here
TARGET_URL=https://hackathon-humanoid-robotics-book-one.vercel.app/
CHUNK_SIZE=1000
CHUNK_OVERLAP=200
```

## Running the Pipeline

### 1. Create main.py
Create the main.py file with the complete pipeline implementation as specified in the feature requirements.

### 2. Execute the Pipeline
```bash
python main.py
```

## Expected Output

The pipeline will:
1. Crawl the target URL and extract all document URLs
2. Extract clean text content from each page
3. Chunk the text with specified overlap
4. Generate embeddings using Cohere
5. Store embeddings in Qdrant Cloud with metadata
6. Log progress and any errors encountered

## Verification

After running the pipeline:
1. Check Qdrant Cloud dashboard to verify vectors are stored
2. Verify the "rag_embedding" collection exists
3. Confirm metadata includes URL, title, and chunk information
4. Review logs for any errors or warnings

## Troubleshooting

### Common Issues
- **API Key Errors**: Verify COHERE_API_KEY and QDRANT_API_KEY are correct
- **URL Access Issues**: Check that TARGET_URL is accessible
- **Rate Limiting**: The pipeline includes retry logic for API rate limits
- **Memory Issues**: Large documents are processed in chunks to prevent memory problems

### Logging
The pipeline logs progress to help troubleshoot issues:
- URL extraction progress
- Text processing status
- Embedding generation status
- Storage success/failure for each chunk