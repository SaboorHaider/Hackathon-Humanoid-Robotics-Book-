import asyncio
from typing import List, Dict, Any
from openai import AsyncOpenAI
from ..models.retrieved_chunk import RetrievedChunk
from ..config.settings import settings
from ..utils.exceptions import OpenAIError


class OpenAIService:
    """
    Service class for interacting with OpenAI API
    """

    def __init__(self):
        self.client = AsyncOpenAI(api_key=settings.openai_api_key)
        self.model = settings.openai_model
        self.temperature = settings.temperature
        self.max_tokens = settings.max_tokens

    async def generate_response(self, query: str, retrieved_chunks: List[RetrievedChunk]) -> str:
        """
        Generate a response based on the user query and retrieved chunks.

        Args:
            query: User's question
            retrieved_chunks: List of relevant chunks retrieved from the vector database

        Returns:
            Generated response string
        """
        try:
            # Format the context from retrieved chunks
            context = self._format_context(retrieved_chunks)

            # Create the system message with instructions for using only the provided context
            system_message = {
                "role": "system",
                "content": (
                    "You are an AI assistant that answers questions based only on the provided context. "
                    "Do not use any general knowledge or information outside of what is provided in the context. "
                    "If the context does not contain information to answer the question, say so explicitly. "
                    "Always cite the source of information when possible."
                )
            }

            # Create the user message with the query and context
            user_message = {
                "role": "user",
                "content": f"Context: {context}\n\nQuestion: {query}\n\nPlease provide a detailed answer based only on the context provided above."
            }

            # Call the OpenAI API
            response = await self.client.chat.completions.create(
                model=self.model,
                messages=[system_message, user_message],
                temperature=self.temperature,
                max_tokens=self.max_tokens,
                timeout=30  # 30 second timeout
            )

            # Extract the response content
            return response.choices[0].message.content

        except Exception as e:
            raise OpenAIError(f"Failed to generate response from OpenAI: {str(e)}")

    def _format_context(self, retrieved_chunks: List[RetrievedChunk]) -> str:
        """
        Format the retrieved chunks into a context string for the LLM.

        Args:
            retrieved_chunks: List of retrieved chunks

        Returns:
            Formatted context string
        """
        if not retrieved_chunks:
            return "No relevant context found."

        context_parts = []
        for i, chunk in enumerate(retrieved_chunks, 1):
            context_parts.append(
                f"Source {i}: {chunk.source_title} - {chunk.page_reference}\n"
                f"Content: {chunk.content}\n"
                f"Similarity Score: {chunk.similarity_score}\n"
            )

        return "\n".join(context_parts)

    async def generate_embedding(self, text: str) -> List[float]:
        """
        Generate an embedding for the given text.

        Args:
            text: Text to generate embedding for

        Returns:
            List of floats representing the embedding
        """
        try:
            response = await self.client.embeddings.create(
                model="text-embedding-ada-002",  # Using a specific embedding model
                input=text
            )
            return response.data[0].embedding
        except Exception as e:
            raise OpenAIError(f"Failed to generate embedding from OpenAI: {str(e)}")

    async def validate_model_access(self) -> bool:
        """
        Validate that the configured OpenAI model is accessible.

        Returns:
            True if model is accessible, False otherwise
        """
        try:
            # Try to make a simple call to validate the API key and model
            response = await self.client.chat.completions.create(
                model=self.model,
                messages=[{"role": "user", "content": "Hello"}],
                max_tokens=5,
                temperature=0
            )
            return True
        except Exception:
            return False