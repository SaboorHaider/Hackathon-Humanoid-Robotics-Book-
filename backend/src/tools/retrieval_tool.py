import asyncio
from typing import Dict, Any, List
from pydantic import BaseModel, Field
from ..services.qdrant_service import QdrantService
from ..services.openai_service import OpenAIService
from ..models.retrieved_chunk import RetrievedChunk
from ..utils.exceptions import RetrievalError


class RetrievalToolConfig(BaseModel):
    """
    Configuration for the retrieval tool
    """
    top_k: int = Field(default=5, description="Number of chunks to retrieve")
    similarity_threshold: float = Field(default=0.7, description="Minimum similarity score threshold")


class RetrievalTool:
    """
    Tool for retrieving relevant chunks from the vector database based on a query
    """

    def __init__(self, qdrant_service: QdrantService, openai_service: OpenAIService):
        self.qdrant_service = qdrant_service
        self.openai_service = openai_service
        self.config = RetrievalToolConfig()

    async def retrieve_chunks(self, query: str, **kwargs) -> List[Dict[str, Any]]:
        """
        Retrieve relevant chunks from the vector database based on the query.

        Args:
            query: Query string to search for
            **kwargs: Additional parameters (top_k, similarity_threshold)

        Returns:
            List of dictionaries containing chunk information
        """
        try:
            # Override config with any provided parameters
            top_k = kwargs.get('top_k', self.config.top_k)
            similarity_threshold = kwargs.get('similarity_threshold', self.config.similarity_threshold)

            # Generate embedding for the query
            query_embedding = await self.openai_service.generate_embedding(query)

            # Retrieve chunks from the vector database
            retrieved_chunks = await self.qdrant_service.retrieve_chunks(
                query_embedding=query_embedding,
                top_k=top_k,
                similarity_threshold=similarity_threshold
            )

            # Convert RetrievedChunk objects to dictionaries for the tool response
            chunks_as_dicts = []
            for chunk in retrieved_chunks:
                chunks_as_dicts.append({
                    "id": chunk.id,
                    "content": chunk.content,
                    "source_title": chunk.source_title,
                    "page_reference": chunk.page_reference,
                    "similarity_score": chunk.similarity_score,
                    "metadata": chunk.metadata
                })

            return chunks_as_dicts

        except Exception as e:
            raise RetrievalError(f"Failed to retrieve chunks: {str(e)}")

    def get_tool_definition(self) -> Dict[str, Any]:
        """
        Get the tool definition for OpenAI function calling.

        Returns:
            Dictionary containing the tool definition
        """
        return {
            "type": "function",
            "function": {
                "name": "retrieve_chunks",
                "description": "Retrieve relevant text chunks from the vector database based on a query",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "query": {
                            "type": "string",
                            "description": "The query to search for in the vector database"
                        },
                        "top_k": {
                            "type": "integer",
                            "description": "Number of chunks to retrieve (default: 5)",
                            "default": 5,
                            "minimum": 1,
                            "maximum": 20
                        },
                        "similarity_threshold": {
                            "type": "number",
                            "description": "Minimum similarity score threshold (default: 0.7)",
                            "default": 0.7,
                            "minimum": 0.0,
                            "maximum": 1.0
                        }
                    },
                    "required": ["query"]
                }
            }
        }

    async def validate_query(self, query: str) -> bool:
        """
        Validate that the query is appropriate for retrieval.

        Args:
            query: Query string to validate

        Returns:
            True if valid, False otherwise
        """
        if not query or len(query.strip()) == 0:
            return False
        if len(query) > 1000:  # Max length validation
            return False
        return True

    async def set_config(self, **kwargs) -> None:
        """
        Update the tool configuration.

        Args:
            **kwargs: Configuration parameters to update
        """
        if 'top_k' in kwargs:
            self.config.top_k = kwargs['top_k']
        if 'similarity_threshold' in kwargs:
            self.config.similarity_threshold = kwargs['similarity_threshold']