# RAG Agent with OpenAI Agents SDK + FastAPI

An AI agent that answers questions using retrieved book context. This service uses OpenAI Agents SDK for the AI agent, FastAPI for the backend service, and Qdrant Cloud for vector storage. The system retrieves relevant book chunks based on user queries and ensures the agent responds only using that context.

## Features

- Query book content via AI agent
- FastAPI backend for API integration
- Configurable agent and vector database connections
- Comprehensive logging and error handling
- Input validation and sanitization

## Prerequisites

- Python 3.8 or higher
- OpenAI API key
- Qdrant Cloud account and collection with book embeddings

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
   pip install -r requirements.txt
   ```

4. **Set up environment variables**
   Create a `.env` file in the backend directory with the following:
   ```env
   OPENAI_API_KEY=your_openai_api_key_here
   QDRANT_URL=your_qdrant_cloud_url
   QDRANT_API_KEY=your_qdrant_api_key
   QDRANT_COLLECTION_NAME=your_collection_name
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

## API Endpoints

- `GET /health`: Health check endpoint
- `POST /api/v1/ask`: Query the RAG agent with a question
- `GET /api/v1/config`: Get current configuration
- `POST /api/v1/config`: Update configuration
- `GET /docs`: Swagger API documentation
- `GET /redoc`: Alternative API documentation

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

## Testing

Run the tests using pytest:

```bash
cd backend
pytest tests/
```

## Architecture

The application follows a service-oriented architecture:

- **Models**: Data validation and serialization using Pydantic
- **Services**: Business logic for Qdrant, OpenAI, and RAG operations
- **Tools**: Custom tools for specific functionality (e.g., retrieval)
- **API**: FastAPI endpoints and routers
- **Config**: Application configuration and settings
- **Utils**: Common utilities for validation, exceptions, and logging

## License

[Specify your license here]