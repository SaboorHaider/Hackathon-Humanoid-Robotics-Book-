import asyncio
from typing import List, Optional, Dict, Any
from qdrant_client import QdrantClient
from qdrant_client.http import models
from qdrant_client.http.models import PointStruct, VectorParams
from ..models.retrieved_chunk import RetrievedChunk
from ..utils.exceptions import VectorDBError
from ..config.settings import settings


class QdrantService:
    """
    Service class for interacting with Qdrant vector database
    """

    def __init__(self):
        self.client = QdrantClient(
            url=settings.qdrant_url,
            api_key=settings.qdrant_api_key,
            timeout=10
        )
        self.collection_name = settings.qdrant_collection_name

    async def initialize_collection(self, vector_size: int = 1536) -> None:
        """
        Initialize the Qdrant collection if it doesn't exist.

        Args:
            vector_size: Size of the embedding vectors
        """
        try:
            # Check if collection exists
            collections = self.client.get_collections()
            collection_names = [collection.name for collection in collections.collections]

            if self.collection_name not in collection_names:
                # Create collection with specified vector size
                self.client.create_collection(
                    collection_name=self.collection_name,
                    vectors_config=VectorParams(size=vector_size, distance=models.Distance.COSINE)
                )
        except Exception as e:
            raise VectorDBError(f"Failed to initialize Qdrant collection: {str(e)}")

    async def store_chunk(self, chunk_id: str, content: str, embedding: List[float],
                         source_title: str, page_reference: str, metadata: Optional[Dict[str, Any]] = None) -> bool:
        """
        Store a text chunk with its embedding in the Qdrant collection.

        Args:
            chunk_id: Unique identifier for the chunk
            content: Text content of the chunk
            embedding: Embedding vector for the chunk
            source_title: Title of the source document
            page_reference: Page or chapter reference in the source
            metadata: Additional metadata about the chunk

        Returns:
            True if successfully stored, False otherwise
        """
        try:
            point = PointStruct(
                id=chunk_id,
                vector=embedding,
                payload={
                    "content": content,
                    "source_title": source_title,
                    "page_reference": page_reference,
                    "metadata": metadata or {}
                }
            )

            self.client.upsert(
                collection_name=self.collection_name,
                points=[point]
            )

            return True
        except Exception as e:
            raise VectorDBError(f"Failed to store chunk in Qdrant: {str(e)}")

    async def retrieve_chunks(self, query_embedding: List[float], top_k: int = 5,
                             similarity_threshold: float = 0.7) -> List[RetrievedChunk]:
        """
        Retrieve relevant text chunks based on the query embedding.

        Args:
            query_embedding: Embedding vector for the query
            top_k: Number of chunks to retrieve
            similarity_threshold: Minimum similarity score threshold

        Returns:
            List of RetrievedChunk objects
        """
        try:
            # Search for similar vectors in the collection
            search_results = self.client.search(
                collection_name=self.collection_name,
                query_vector=query_embedding,
                limit=top_k,
                score_threshold=similarity_threshold
            )

            retrieved_chunks = []
            for result in search_results:
                chunk = RetrievedChunk(
                    id=result.id,
                    content=result.payload.get("content", ""),
                    source_title=result.payload.get("source_title", ""),
                    page_reference=result.payload.get("page_reference", ""),
                    similarity_score=result.score,
                    metadata=result.payload.get("metadata", {})
                )
                retrieved_chunks.append(chunk)

            return retrieved_chunks
        except Exception as e:
            raise VectorDBError(f"Failed to retrieve chunks from Qdrant: {str(e)}")

    async def delete_chunk(self, chunk_id: str) -> bool:
        """
        Delete a chunk from the Qdrant collection.

        Args:
            chunk_id: ID of the chunk to delete

        Returns:
            True if successfully deleted, False otherwise
        """
        try:
            self.client.delete(
                collection_name=self.collection_name,
                points_selector=models.PointIdsList(points=[chunk_id])
            )
            return True
        except Exception as e:
            raise VectorDBError(f"Failed to delete chunk from Qdrant: {str(e)}")

    async def get_chunk_by_id(self, chunk_id: str) -> Optional[RetrievedChunk]:
        """
        Get a specific chunk by its ID.

        Args:
            chunk_id: ID of the chunk to retrieve

        Returns:
            RetrievedChunk object if found, None otherwise
        """
        try:
            points = self.client.retrieve(
                collection_name=self.collection_name,
                ids=[chunk_id]
            )

            if points:
                point = points[0]
                return RetrievedChunk(
                    id=point.id,
                    content=point.payload.get("content", ""),
                    source_title=point.payload.get("source_title", ""),
                    page_reference=point.payload.get("page_reference", ""),
                    similarity_score=1.0,  # Exact match
                    metadata=point.payload.get("metadata", {})
                )
            return None
        except Exception as e:
            raise VectorDBError(f"Failed to get chunk from Qdrant: {str(e)}")

    async def get_all_chunks(self, limit: int = 100) -> List[RetrievedChunk]:
        """
        Get all chunks from the collection (up to limit).

        Args:
            limit: Maximum number of chunks to return

        Returns:
            List of RetrievedChunk objects
        """
        try:
            points = self.client.scroll(
                collection_name=self.collection_name,
                limit=limit
            )

            retrieved_chunks = []
            for point in points[0]:  # points is a tuple (points, next_page_offset)
                chunk = RetrievedChunk(
                    id=point.id,
                    content=point.payload.get("content", ""),
                    source_title=point.payload.get("source_title", ""),
                    page_reference=point.payload.get("page_reference", ""),
                    similarity_score=1.0,  # Exact match
                    metadata=point.payload.get("metadata", {})
                )
                retrieved_chunks.append(chunk)

            return retrieved_chunks
        except Exception as e:
            raise VectorDBError(f"Failed to get all chunks from Qdrant: {str(e)}")