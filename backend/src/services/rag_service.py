import asyncio
from typing import List, Optional, Dict, Any
from datetime import datetime
import time
from ..models.query_request import QueryRequest
from ..models.agent_response import AgentResponse
from ..models.retrieved_chunk import RetrievedChunk
from ..models.query_history import QueryHistory
from ..services.qdrant_service import QdrantService
from ..services.openai_service import OpenAIService
from ..config.settings import settings
from ..utils.exceptions import RAGException, RetrievalError, GenerationError
from ..utils.validation import validate_query_length, sanitize_input
from ..utils.logging import get_logger


class RAGService:
    """
    Main service class that coordinates retrieval and generation for the RAG system
    """

    def __init__(self):
        self.qdrant_service = QdrantService()
        self.openai_service = OpenAIService()
        self.logger = get_logger(__name__)

    async def process_query(self, query_request: QueryRequest) -> AgentResponse:
        """
        Process a user query through the RAG pipeline.

        Args:
            query_request: QueryRequest object containing the user's query and parameters

        Returns:
            AgentResponse object with the answer and source information
        """
        start_time = time.time()
        query_id = f"query_{int(time.time() * 1000000)}"  # Generate unique query ID

        self.logger.info(f"Processing query {query_id}: {query_request.query[:50]}...")

        try:
            # Validate the query
            await self._validate_query(query_request)

            # Sanitize the input
            sanitized_query = sanitize_input(query_request.query)
            self.logger.debug(f"Query {query_id} sanitized successfully")

            # Generate embedding for the query
            self.logger.debug(f"Generating embedding for query {query_id}")
            query_embedding = await self.openai_service.generate_embedding(sanitized_query)

            # Retrieve relevant chunks from the vector database
            self.logger.debug(f"Retrieving chunks for query {query_id}")
            retrieved_chunks = await self.qdrant_service.retrieve_chunks(
                query_embedding=query_embedding,
                top_k=query_request.max_chunks,
                similarity_threshold=query_request.similarity_threshold
            )
            self.logger.info(f"Retrieved {len(retrieved_chunks)} chunks for query {query_id}")

            # Generate response using the retrieved chunks
            self.logger.debug(f"Generating response for query {query_id}")
            answer = await self.openai_service.generate_response(
                query=sanitized_query,
                retrieved_chunks=retrieved_chunks
            )

            # Calculate a confidence score based on the number and quality of retrieved chunks
            confidence = self._calculate_confidence(retrieved_chunks)

            # Create and return the agent response
            agent_response = AgentResponse(
                answer=answer,
                source_chunks=retrieved_chunks,
                confidence=confidence,
                query_id=query_id
            )

            processing_time = time.time() - start_time
            self.logger.info(f"Query {query_id} processed successfully in {processing_time:.2f}s")

            return agent_response

        except RetrievalError as e:
            processing_time = time.time() - start_time
            self.logger.error(f"Retrieval error for query {query_id} after {processing_time:.2f}s: {str(e)}")
            raise e
        except GenerationError as e:
            processing_time = time.time() - start_time
            self.logger.error(f"Generation error for query {query_id} after {processing_time:.2f}s: {str(e)}")
            raise e
        except Exception as e:
            processing_time = time.time() - start_time
            self.logger.error(f"Unexpected error for query {query_id} after {processing_time:.2f}s: {str(e)}")
            raise RAGException(f"Error processing query: {str(e)}")

    async def _validate_query(self, query_request: QueryRequest) -> None:
        """
        Validate the incoming query request.

        Args:
            query_request: QueryRequest object to validate
        """
        # Validate query length
        if not validate_query_length(query_request.query, min_length=1, max_length=1000):
            raise RAGException("Query must be between 1 and 1000 characters", "VALIDATION_ERROR")

        # Additional validation can be added here as needed

    def _calculate_confidence(self, retrieved_chunks: List[RetrievedChunk]) -> float:
        """
        Calculate a confidence score based on the retrieved chunks.

        Args:
            retrieved_chunks: List of retrieved chunks

        Returns:
            Confidence score between 0.0 and 1.0
        """
        if not retrieved_chunks:
            return 0.1  # Low confidence if no chunks retrieved

        # Calculate average similarity score
        total_score = sum(chunk.similarity_score for chunk in retrieved_chunks)
        avg_score = total_score / len(retrieved_chunks)

        # Calculate score based on number of chunks (more chunks = higher confidence, up to a point)
        chunk_factor = min(len(retrieved_chunks) / 5.0, 1.0)  # Cap at 1.0 for 5+ chunks

        # Combine factors for final confidence
        confidence = (avg_score * 0.7) + (chunk_factor * 0.3)

        return min(confidence, 1.0)  # Ensure confidence doesn't exceed 1.0

    async def store_document_chunks(self, chunks_data: List[Dict]) -> bool:
        """
        Store document chunks in the vector database.

        Args:
            chunks_data: List of dictionaries containing chunk data
                        Each dict should have: id, content, embedding, source_title, page_reference, metadata

        Returns:
            True if successfully stored, False otherwise
        """
        try:
            for chunk_data in chunks_data:
                success = await self.qdrant_service.store_chunk(
                    chunk_id=chunk_data['id'],
                    content=chunk_data['content'],
                    embedding=chunk_data['embedding'],
                    source_title=chunk_data['source_title'],
                    page_reference=chunk_data['page_reference'],
                    metadata=chunk_data.get('metadata', {})
                )
                if not success:
                    return False
            return True
        except Exception as e:
            raise RAGException(f"Error storing document chunks: {str(e)}")

    async def initialize_services(self) -> None:
        """
        Initialize the underlying services (e.g., create collections if they don't exist).
        """
        await self.qdrant_service.initialize_collection()

    async def get_relevant_chunks(self, query: str, top_k: int = 5, similarity_threshold: float = 0.7) -> List[RetrievedChunk]:
        """
        Get relevant chunks for a query without generating a response.

        Args:
            query: Query string
            top_k: Number of chunks to retrieve
            similarity_threshold: Minimum similarity score threshold

        Returns:
            List of RetrievedChunk objects
        """
        # Sanitize the input
        sanitized_query = sanitize_input(query)

        # Generate embedding for the query
        query_embedding = await self.openai_service.generate_embedding(sanitized_query)

        # Retrieve relevant chunks
        retrieved_chunks = await self.qdrant_service.retrieve_chunks(
            query_embedding=query_embedding,
            top_k=top_k,
            similarity_threshold=similarity_threshold
        )

        return retrieved_chunks