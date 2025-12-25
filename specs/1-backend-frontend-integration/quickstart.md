# Quickstart Guide: Backend-Frontend Integration

**Feature**: 1-backend-frontend-integration
**Created**: 2025-12-25

## Prerequisites

- Python 3.8+ with pip
- Node.js 16+ with npm
- Git
- FastAPI backend running
- Docusaurus frontend running

## Setup Backend

1. Navigate to your backend directory:
   ```bash
   cd backend
   ```

2. Install dependencies:
   ```bash
   pip install fastapi uvicorn pydantic
   ```

3. Start the backend server:
   ```bash
   uvicorn main:app --reload --port 8000
   ```

## Setup Frontend

1. Navigate to your frontend directory:
   ```bash
   cd frontend_book
   ```

2. Install dependencies:
   ```bash
   npm install
   ```

3. Start the Docusaurus development server:
   ```bash
   npm run start
   ```

## API Endpoint

The query endpoint is available at:
- **URL**: `http://localhost:8000/api/query`
- **Method**: POST
- **Content-Type**: application/json

## Example Request

```json
{
  "query": "How do I configure the robot's movement parameters?",
  "context": "The robot's movement parameters can be configured through the configuration file...",
  "page_url": "http://localhost:3000/docs/robot-configuration"
}
```

## Example Response

```json
{
  "response": "To configure the robot's movement parameters, you need to modify the config.yaml file...",
  "sources": ["/docs/robot-configuration.md", "/docs/movement-controls.md"],
  "confidence": 0.85,
  "timestamp": "2023-10-01T12:00:05Z",
  "query_id": "query-12345"
}
```

## Frontend Integration

To integrate the query functionality in Docusaurus:

1. Create a React component for the query interface
2. Use the `fetch` API or `axios` to call the backend endpoint
3. Handle loading states and error cases appropriately
4. Display the response in a user-friendly format

## Testing

1. Verify the backend is running: `curl http://localhost:8000/`
2. Test the query endpoint with a sample request
3. Verify the frontend can communicate with the backend
4. Test error handling scenarios

## Troubleshooting

- **CORS errors**: Ensure your backend allows requests from the frontend origin
- **Timeout errors**: Increase timeout values if RAG processing takes longer than expected
- **Connection errors**: Verify both backend and frontend are running on expected ports