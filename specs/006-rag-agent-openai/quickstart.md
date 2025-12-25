# Quickstart: RAG Agent with OpenAI Agents SDK + FastAPI

## Prerequisites

- Python 3.8 or higher
- OpenAI API key
- Qdrant Cloud account and collection with book embeddings
- Git

## Setup

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd <repository-name>
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r backend/requirements.txt
   ```

4. **Set up environment variables**
   Create a `.env` file in the backend directory with the following:
   ```env
   OPENAI_API_KEY=your_openai_api_key_here
   QDRANT_URL=your_qdrant_cloud_url
   QDRANT_API_KEY=your_qdrant_api_key
   QDRANT_COLLECTION_NAME=your_collection_name
   ```

5. **Install backend dependencies**
   ```bash
   cd backend
   pip install -r requirements.txt
   ```

## Running the Service

1. **Start the FastAPI server**
   ```bash
   cd backend
   uvicorn main:app --reload --port 8000
   ```

2. **Access the API documentation**
   - Open your browser to `http://localhost:8000/docs`
   - The Swagger UI will show all available endpoints

## Testing the Service

1. **Test the health endpoint**
   ```bash
   curl http://localhost:8000/health
   ```

2. **Query the RAG agent**
   ```bash
   curl -X POST http://localhost:8000/ask \
     -H "Content-Type: application/json" \
     -d '{
       "query": "What is the main theme of the book?",
       "max_chunks": 5,
       "similarity_threshold": 0.7
     }'
   ```

## Environment Configuration

The following environment variables are required:

- `OPENAI_API_KEY`: Your OpenAI API key
- `QDRANT_URL`: URL of your Qdrant Cloud instance
- `QDRANT_API_KEY`: API key for your Qdrant Cloud instance
- `QDRANT_COLLECTION_NAME`: Name of the collection containing book embeddings

Optional variables:
- `OPENAI_MODEL`: OpenAI model to use (default: "gpt-4-turbo")
- `TEMPERATURE`: Temperature for responses (default: 0.3)
- `MAX_TOKENS`: Maximum tokens in response (default: 1000)
- `TOP_K`: Number of chunks to retrieve (default: 5)

## API Endpoints

- `GET /health`: Health check endpoint
- `POST /ask`: Query the RAG agent with a question
- `GET /docs`: Swagger API documentation
- `GET /redoc`: Alternative API documentation

## Troubleshooting

1. **API Key Issues**: Verify your OpenAI and Qdrant API keys are correct and have proper permissions
2. **Connection Issues**: Check that your Qdrant URL is accessible
3. **Response Quality**: Adjust the `similarity_threshold` parameter to get more or fewer results