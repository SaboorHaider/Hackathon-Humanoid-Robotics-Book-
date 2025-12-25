# Quickstart Guide: Retrieval & Pipeline Validation

## Overview
This guide will help you set up and run the retrieval and validation module for the RAG pipeline.

## Prerequisites
- Python 3.8+
- Access to Qdrant Cloud (with the same collection created in Spec 1)
- Cohere API key (same as used in Spec 1)
- Git

## Setup Instructions

### 1. Clone the Repository
```bash
git clone [repository-url]
cd [repository-name]
```

### 2. Navigate to Backend Directory
```bash
cd backend
```

### 3. Create Virtual Environment (Recommended)
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 4. Install Dependencies
```bash
pip install -r requirements.txt
```

### 5. Set Up Environment Variables
Create a `.env` file in the backend directory with the following content:

```env
QDRANT_API_KEY=your_qdrant_cloud_api_key
QDRANT_URL=your_qdrant_cloud_url
COHERE_API_KEY=your_cohere_api_key
COLLECTION_NAME=rag_embedding
```

**Note**: Use the same credentials that were used for the embedding pipeline in Spec 1.

## Running the Retrieval Module

### 1. Run the Basic Retrieval
```bash
python -m retrieval.main --query "humanoid robot navigation"
```

### 2. Run Validation Tests
```bash
python -m retrieval.validator --run-tests
```

### 3. Run Performance Tests
```bash
python -m retrieval.validator --run-performance-tests
```

## Configuration Options

### Query Parameters
- `--query`: Text query for retrieval (required)
- `--top-k`: Number of results to return (default: 5)
- `--min-score`: Minimum similarity threshold (default: 0.3)
- `--collection`: Qdrant collection name (default: rag_embedding)

### Validation Parameters
- `--run-tests`: Run basic functionality tests
- `--run-performance-tests`: Run performance validation
- `--test-query`: Specific query to test (default: "humanoid robot navigation")
- `--num-tests`: Number of tests to run (default: 10)

## Example Usage

### Basic Retrieval
```bash
python -m retrieval.main --query "Isaac ROS VSLAM" --top-k 3
```

### Validation with Specific Query
```bash
python -m retrieval.validator --test-query "humanoid robot navigation" --num-tests 5
```

## Testing

### Run All Tests
```bash
cd backend
python -m pytest tests/retrieval/ -v
```

### Run Specific Test File
```bash
python -m pytest tests/retrieval/test_retrieval.py -v
```

## Troubleshooting

### Common Issues

1. **Connection Errors**: Verify that QDRANT_URL and QDRANT_API_KEY are correct
2. **No Results**: Check that the embedding pipeline from Spec 1 completed successfully and vectors were stored
3. **Authentication Errors**: Verify COHERE_API_KEY is correct and has proper permissions

### Verification Steps
1. Verify the Qdrant collection exists and has vectors:
   ```bash
   python -c "from retrieval.client import QdrantClientWrapper; client = QdrantClientWrapper(); print(client.get_collection_info())"
   ```
2. Verify basic connectivity:
   ```bash
   python -m retrieval.main --query "test" --top-k 1
   ```

## Expected Output

### Successful Retrieval
```
Query: "humanoid robot navigation"
Results (2.1s):
1. [0.87] Isaac ROS: VSLAM, Navigation, and Hardware Acceleration (https://...)
2. [0.82] Nav2 Path Planning for Bipedal Humanoid Movement (https://...)
3. [0.75] Gazebo Physics Simulation (https://...)
```

### Successful Validation
```
Validation Results:
- Basic retrieval: PASSED
- Metadata mapping: PASSED
- Performance: PASSED (avg 1.8s)
- Pipeline stability: PASSED
All tests passed successfully!
```