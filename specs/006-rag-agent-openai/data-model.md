# Data Model: RAG Agent with OpenAI Agents SDK + FastAPI

## Entity: QueryRequest
**Description**: User's question about book content, including any additional parameters for the retrieval process

**Fields**:
- `query` (str): The user's question about the book content (required)
- `max_chunks` (int): Maximum number of chunks to retrieve (default: 5, range: 1-10)
- `similarity_threshold` (float): Minimum similarity score for retrieved chunks (default: 0.7, range: 0.0-1.0)
- `temperature` (float): Temperature parameter for the OpenAI response (default: 0.3, range: 0.0-2.0)

**Validation Rules**:
- `query` must be between 1 and 1000 characters
- `max_chunks` must be between 1 and 10
- `similarity_threshold` must be between 0.0 and 1.0
- `temperature` must be between 0.0 and 2.0

## Entity: RetrievedChunk
**Description**: Book content segments retrieved from the vector database that are relevant to the user's query

**Fields**:
- `id` (str): Unique identifier for the chunk
- `content` (str): The text content of the chunk
- `source_title` (str): Title of the source document
- `page_reference` (str): Page or chapter reference in the source
- `similarity_score` (float): Similarity score to the user's query (0.0-1.0)
- `metadata` (dict): Additional metadata about the chunk

**Validation Rules**:
- `id` must be unique
- `content` must not be empty
- `similarity_score` must be between 0.0 and 1.0

## Entity: AgentResponse
**Description**: The AI-generated answer based on the retrieved chunks, with optional metadata about sources

**Fields**:
- `answer` (str): The AI-generated answer to the user's query
- `source_chunks` (List[RetrievedChunk]): List of chunks that were used to generate the answer
- `confidence` (float): Confidence score of the response (0.0-1.0)
- `timestamp` (datetime): Time when the response was generated
- `query_id` (str): ID linking this response to the original query

**Validation Rules**:
- `answer` must not be empty
- `source_chunks` must contain at least one chunk
- `confidence` must be between 0.0 and 1.0
- `timestamp` must be current time

## Entity: AgentConfig
**Description**: Configuration parameters for the OpenAI agent and retrieval process

**Fields**:
- `openai_model` (str): OpenAI model to use (default: "gpt-4-turbo")
- `temperature` (float): Default temperature for responses (default: 0.3)
- `max_tokens` (int): Maximum tokens in response (default: 1000)
- `top_k` (int): Number of chunks to retrieve (default: 5)
- `qdrant_collection` (str): Name of the Qdrant collection to search
- `similarity_threshold` (float): Default similarity threshold (default: 0.7)

**Validation Rules**:
- `openai_model` must be a valid OpenAI model
- `temperature` must be between 0.0 and 2.0
- `max_tokens` must be between 1 and 4096
- `top_k` must be between 1 and 20
- `qdrant_collection` must not be empty

## Entity: QueryHistory
**Description**: Record of user queries and system responses for analytics and debugging

**Fields**:
- `id` (str): Unique identifier for the query record
- `user_query` (str): Original user query
- `response` (AgentResponse): The system's response to the query
- `timestamp` (datetime): Time when query was processed
- `user_id` (str): Optional user identifier
- `session_id` (str): Session identifier for grouping related queries

**Validation Rules**:
- `id` must be unique
- `user_query` must not be empty
- `response` must be a valid AgentResponse object
- `timestamp` must be current time