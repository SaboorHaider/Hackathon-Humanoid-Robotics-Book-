import sys
import logging
import argparse
import cohere
import time
from typing import List
from .client import QdrantClientWrapper
from .validator import RetrievalValidator
from .models import Query
from .config import Config


def setup_logging():
    """Set up logging configuration."""
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s'
    )


def retrieve(query_text: str, top_k: int = 5, min_score: float = 0.3):
    """
    Retrieve relevant document chunks for a given query.

    Args:
        query_text: The search query text
        top_k: Number of results to return
        min_score: Minimum similarity threshold
    """
    try:
        # Validate configuration
        Config.validate()

        # Initialize clients
        qdrant_client = QdrantClientWrapper()
        cohere_client = cohere.Client(Config.COHERE_API_KEY)

        # Create query object
        query = Query(text=query_text, top_k=top_k, min_score=min_score)

        # Generate embedding for the query
        print(f"Generating embedding for query: '{query_text}'")
        response = cohere_client.embed(
            texts=[query.text],
            model="embed-multilingual-v2.0"
        )
        query_embedding = response.embeddings[0]

        # Perform retrieval
        print(f"Searching for similar documents...")
        start_time = time.time()
        chunks = qdrant_client.retrieve_chunks(query_embedding, query)
        retrieval_time = time.time() - start_time

        # Print results
        print(f"\nQuery: '{query_text}'")
        print(f"Results ({retrieval_time:.2f}s):")
        if chunks:
            for i, chunk in enumerate(chunks, 1):
                print(f"{i}. [{chunk.score:.2f}] {chunk.metadata.title} ({chunk.metadata.url})")
                print(f"   Preview: {chunk.content[:100]}...")
        else:
            print("No relevant results found.")

        return chunks

    except Exception as e:
        logging.error(f"Error during retrieval: {e}")
        print(f"Error: {e}")
        return []


def validate_pipeline(run_tests: bool = True, test_query: str = "humanoid robot navigation", num_tests: int = 10):
    """
    Validate the retrieval pipeline.

    Args:
        run_tests: Whether to run basic functionality tests
        test_query: Specific query to test
        num_tests: Number of tests to run for stability validation
    """
    try:
        # Initialize validator
        validator = RetrievalValidator()

        if run_tests:
            print("Running all validation tests...")
            reports = validator.run_all_validations()
            validator.print_validation_results(reports)
        else:
            # Run specific validations
            print(f"Running validation for query: '{test_query}'")
            basic_report = validator.validate_basic_retrieval(test_query)
            metadata_report = validator.validate_metadata_mapping(test_query)
            performance_report = validator.validate_performance(test_query)
            stability_report = validator.validate_pipeline_stability(num_tests)

            validator.print_validation_results([basic_report, metadata_report, performance_report, stability_report])

    except Exception as e:
        logging.error(f"Error during validation: {e}")
        print(f"Error: {e}")


def main():
    """Main entry point for the retrieval module."""
    setup_logging()

    parser = argparse.ArgumentParser(description='RAG Retrieval Module')
    parser.add_argument('--query', type=str, help='Text query for retrieval')
    parser.add_argument('--top-k', type=int, default=5, help='Number of results to return (default: 5)')
    parser.add_argument('--min-score', type=float, default=0.3, help='Minimum similarity threshold (default: 0.3)')
    parser.add_argument('--validate', action='store_true', help='Run validation tests')
    parser.add_argument('--test-query', type=str, default="humanoid robot navigation",
                       help='Test query for validation (default: "humanoid robot navigation")')
    parser.add_argument('--num-tests', type=int, default=10, help='Number of tests for stability validation (default: 10)')

    args = parser.parse_args()

    if args.validate:
        validate_pipeline(run_tests=True, test_query=args.test_query, num_tests=args.num_tests)
    elif args.query:
        retrieve(args.query, args.top_k, args.min_score)
    else:
        print("Usage:")
        print("  python -m retrieval.main --query 'your query here'")
        print("  python -m retrieval.main --validate")
        print("\nExamples:")
        print("  python -m retrieval.main --query 'humanoid robot navigation' --top-k 3")
        print("  python -m retrieval.main --validate --test-query 'Isaac ROS VSLAM'")


if __name__ == "__main__":
    main()