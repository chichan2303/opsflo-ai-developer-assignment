
# System Architecture

## Task 1 – Intelligent Maintenance Agent

```text
User Complaint
      |
      v
Input Validation
      |
      v
Gemini AI Classifier
      |
      v
Pydantic Validation
      |
      v
Category and Priority
      |
      v
Structured JSON Output
      |
      +----------------+
      |                |
      v                v
   JSON File       SQLite Database
```

## Task 4 – Maintenance RAG Assistant

```text
Maintenance Documents
      |
      v
Document Loader
      |
      v
Text Chunking
      |
      v
Gemini Embeddings
      |
      v
ChromaDB Vector Database
      |
      v
User Query
      |
      v
Semantic Retrieval
      |
      v
Retrieved Document Chunks
      |
      v
Gemini LLM
      |
      v
Context-Grounded Answer
      |
      v
Retrieval Logging
```

## Architecture Explanation

### Task 1

The application accepts a natural-language maintenance complaint, uses Gemini to classify the issue and assign priority, validates the response with Pydantic, and stores the result in JSON and SQLite.

### Task 4

The application loads maintenance documents, splits them into chunks, generates embeddings and stores them in ChromaDB. When a user asks a question, relevant chunks are retrieved and supplied to Gemini to generate an answer based on the available context. Retrieval details and generated answers are logged.
