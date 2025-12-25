import logging
import time
import cohere
from typing import List, Dict, Any
from datetime import datetime
from .client import QdrantClientWrapper
from .models import Query, ValidationReport, RetrievedChunk
from .config import Config


class RetrievalValidator:
    """Validator for the RAG retrieval pipeline."""

    def __init__(self):
        """Initialize the validator with required clients."""
        Config.validate()
        self.qdrant_client = QdrantClientWrapper()
        self.cohere_client = cohere.Client(Config.COHERE_API_KEY)
        logging.info("Retrieval validator initialized")

    def validate_basic_retrieval(self, test_query: str = "humanoid robot navigation") -> ValidationReport:
        """
        Validate basic retrieval functionality.

        Args:
            test_query: Query to test retrieval with

        Returns:
            ValidationReport with results
        """
        start_time = time.time()
        details = {}

        try:
            # Create query object
            query = Query(text=test_query, top_k=3, min_score=0.1)

            # Generate embedding for the query
            response = self.cohere_client.embed(
                texts=[query.text],
                model="embed-multilingual-v2.0"
            )
            query_embedding = response.embeddings[0]

            # Perform retrieval
            chunks = self.qdrant_client.retrieve_chunks(query_embedding, query)

            # Validate results
            success = len(chunks) > 0
            details = {
                "query": test_query,
                "results_count": len(chunks),
                "first_result_score": chunks[0].score if chunks else None,
                "first_result_url": chunks[0].metadata.url if chunks else None
            }

            execution_time = time.time() - start_time
            return ValidationReport(
                test_name="Basic Retrieval Test",
                passed=success,
                execution_time=execution_time,
                details=details,
                timestamp=datetime.now()
            )

        except Exception as e:
            execution_time = time.time() - start_time
            details = {
                "error": str(e),
                "query": test_query
            }
            return ValidationReport(
                test_name="Basic Retrieval Test",
                passed=False,
                execution_time=execution_time,
                details=details,
                timestamp=datetime.now()
            )

    def validate_metadata_mapping(self, test_query: str = "Isaac ROS VSLAM") -> ValidationReport:
        """
        Validate that retrieved chunks have correct metadata mapping.

        Args:
            test_query: Query to test metadata mapping with

        Returns:
            ValidationReport with results
        """
        start_time = time.time()
        details = {}

        try:
            # Create query object
            query = Query(text=test_query, top_k=5, min_score=0.1)

            # Generate embedding for the query
            response = self.cohere_client.embed(
                texts=[query.text],
                model="embed-multilingual-v2.0"
            )
            query_embedding = response.embeddings[0]

            # Perform retrieval
            chunks = self.qdrant_client.retrieve_chunks(query_embedding, query)

            # Validate metadata
            success = True
            for chunk in chunks:
                if not chunk.metadata.url or not chunk.metadata.title:
                    success = False
                    break

            details = {
                "query": test_query,
                "chunks_with_metadata": len([c for c in chunks if c.metadata.url and c.metadata.title]),
                "total_chunks": len(chunks),
                "metadata_valid": success
            }

            execution_time = time.time() - start_time
            return ValidationReport(
                test_name="Metadata Mapping Test",
                passed=success,
                execution_time=execution_time,
                details=details,
                timestamp=datetime.now()
            )

        except Exception as e:
            execution_time = time.time() - start_time
            details = {
                "error": str(e),
                "query": test_query
            }
            return ValidationReport(
                test_name="Metadata Mapping Test",
                passed=False,
                execution_time=execution_time,
                details=details,
                timestamp=datetime.now()
            )

    def validate_performance(self, test_query: str = "humanoid robot navigation") -> ValidationReport:
        """
        Validate retrieval performance (latency).

        Args:
            test_query: Query to test performance with

        Returns:
            ValidationReport with results
        """
        start_time = time.time()
        details = {}

        try:
            # Create query object
            query = Query(text=test_query, top_k=5, min_score=0.1)

            # Generate embedding for the query
            response = self.cohere_client.embed(
                texts=[query.text],
                model="embed-multilingual-v2.0"
            )
            query_embedding = response.embeddings[0]

            # Measure retrieval time
            retrieval_start = time.time()
            chunks = self.qdrant_client.retrieve_chunks(query_embedding, query)
            retrieval_time = time.time() - retrieval_start

            # Validate performance (should be under 2 seconds)
            success = retrieval_time < 2.0

            details = {
                "query": test_query,
                "retrieval_time": retrieval_time,
                "results_count": len(chunks),
                "performance_target_met": success
            }

            execution_time = time.time() - start_time
            return ValidationReport(
                test_name="Performance Test",
                passed=success,
                execution_time=execution_time,
                details=details,
                timestamp=datetime.now()
            )

        except Exception as e:
            execution_time = time.time() - start_time
            details = {
                "error": str(e),
                "query": test_query
            }
            return ValidationReport(
                test_name="Performance Test",
                passed=False,
                execution_time=execution_time,
                details=details,
                timestamp=datetime.now()
            )

    def validate_pipeline_stability(self, num_tests: int = 10) -> ValidationReport:
        """
        Validate pipeline stability by running multiple queries.

        Args:
            num_tests: Number of tests to run

        Returns:
            ValidationReport with results
        """
        start_time = time.time()
        details = {}

        try:
            success_count = 0
            errors = []

            for i in range(num_tests):
                test_query = f"test query {i}"
                try:
                    # Create query object
                    query = Query(text=test_query, top_k=1, min_score=0.1)

                    # Generate embedding for the query
                    response = self.cohere_client.embed(
                        texts=[query.text],
                        model="embed-multilingual-v2.0"
                    )
                    query_embedding = response.embeddings[0]

                    # Perform retrieval
                    chunks = self.qdrant_client.retrieve_chunks(query_embedding, query)
                    success_count += 1
                except Exception as e:
                    errors.append(str(e))

            # Validate stability (at least 80% success rate)
            success_rate = success_count / num_tests
            success = success_rate >= 0.8

            details = {
                "total_tests": num_tests,
                "successful_tests": success_count,
                "success_rate": success_rate,
                "errors": errors,
                "stability_target_met": success
            }

            execution_time = time.time() - start_time
            return ValidationReport(
                test_name="Pipeline Stability Test",
                passed=success,
                execution_time=execution_time,
                details=details,
                timestamp=datetime.now()
            )

        except Exception as e:
            execution_time = time.time() - start_time
            details = {
                "error": str(e),
                "total_tests": num_tests
            }
            return ValidationReport(
                test_name="Pipeline Stability Test",
                passed=False,
                execution_time=execution_time,
                details=details,
                timestamp=datetime.now()
            )

    def run_all_validations(self) -> List[ValidationReport]:
        """
        Run all validation tests.

        Returns:
            List of ValidationReport objects
        """
        logging.info("Starting all validations...")
        reports = []

        # Run basic retrieval test
        reports.append(self.validate_basic_retrieval())

        # Run metadata validation
        reports.append(self.validate_metadata_mapping())

        # Run performance validation
        reports.append(self.validate_performance())

        # Run stability validation
        reports.append(self.validate_pipeline_stability())

        return reports

    def print_validation_results(self, reports: List[ValidationReport]) -> None:
        """
        Print validation results in a readable format.

        Args:
            reports: List of validation reports to print
        """
        print("\n" + "="*50)
        print("RAG PIPELINE VALIDATION RESULTS")
        print("="*50)

        all_passed = True
        for report in reports:
            status = "PASSED" if report.passed else "FAILED"
            print(f"\n{report.test_name}: {status}")
            print(f"  Time: {report.execution_time:.2f}s")
            print(f"  Details: {report.details}")

            if not report.passed:
                all_passed = False

        print("\n" + "="*50)
        if all_passed:
            print("🎉 ALL VALIDATIONS PASSED!")
        else:
            print("❌ SOME VALIDATIONS FAILED!")
        print("="*50)