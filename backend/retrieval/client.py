import logging
from typing import List, Optional, Dict
from qdrant_client import QdrantClient
from qdrant_client.http import models
from qdrant_client.http.models import PointStruct, ScoredPoint
from .models import Query, RetrievedChunk, Metadata
from .config import Config


class QdrantClientWrapper:
    """Wrapper for Qdrant client with connection management and retrieval operations."""

    def __init__(self):
        """Initialize the Qdrant client with configuration."""
        Config.validate()

        self.client = QdrantClient(
            url=Config.QDRANT_URL,
            api_key=Config.QDRANT_API_KEY,
            timeout=Config.DEFAULT_TIMEOUT
        )
        self.collection_name = Config.COLLECTION_NAME
        logging.info(f"Qdrant client initialized for collection: {self.collection_name}")

    def search(self, query_embedding: List[float], query_obj: Query) -> List[ScoredPoint]:
        """
        Perform vector similarity search in Qdrant.

        Args:
            query_embedding: The embedding vector to search for
            query_obj: Query object with parameters

        Returns:
            List of scored points from Qdrant
        """
        try:
            results = self.client.search(
                collection_name=self.collection_name,
                query_vector=query_embedding,
                limit=query_obj.top_k,
                score_threshold=query_obj.min_score,
                with_payload=True
            )
            logging.info(f"Search completed successfully, found {len(results)} results")
            return results
        except Exception as e:
            logging.error(f"Error during Qdrant search: {e}")
            raise

    def get_collection_info(self) -> Dict:
        """Get information about the collection."""
        try:
            collection_info = self.client.get_collection(self.collection_name)
            return {
                "name": collection_info.config.params.vectors.size,
                "vector_size": collection_info.config.params.vectors.size,
                "distance": collection_info.config.params.vectors.distance,
                "points_count": collection_info.points_count
            }
        except Exception as e:
            logging.error(f"Error getting collection info: {e}")
            return {"error": str(e)}

    def retrieve_chunks(self, query_embedding: List[float], query_obj: Query) -> List[RetrievedChunk]:
        """
        Retrieve chunks based on the query embedding.

        Args:
            query_embedding: The embedding vector to search for
            query_obj: Query object with parameters

        Returns:
            List of RetrievedChunk objects
        """
        scored_points = self.search(query_embedding, query_obj)
        chunks = []

        for point in scored_points:
            # Extract metadata from payload
            payload = point.payload
            metadata = Metadata(
                url=payload.get('url', ''),
                title=payload.get('title', ''),
                chunk_index=payload.get('chunk_index', 0),
                content_preview=payload.get('content_preview', ''),
                document_id=payload.get('document_id', ''),
                start_pos=payload.get('start_pos', 0),
                end_pos=payload.get('end_pos', 0)
            )

            # Create RetrievedChunk object
            chunk = RetrievedChunk(
                id=str(point.id),
                content=payload.get('content_preview', ''),
                score=point.score,
                metadata=metadata,
                vector_id=str(point.id)
            )
            chunks.append(chunk)

        return chunks