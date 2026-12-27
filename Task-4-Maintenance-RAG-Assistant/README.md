
# Maintenance RAG Assistant

## 1. Project Overview

The Maintenance RAG Assistant is an AI-powered application that answers industrial maintenance questions using a document-based knowledge base.

It uses Retrieval-Augmented Generation (RAG) to retrieve relevant information from maintenance documents before generating an answer using Google's Gemini AI.

The assistant is designed to generate answers grounded in retrieved content and indicate when the available knowledge base does not provide sufficient information.

## 2. Features

- Loads multiple maintenance-related text documents.
- Splits documents into smaller text chunks.
- Generates embeddings using Gemini.
- Stores embeddings in ChromaDB.
- Performs semantic similarity-based retrieval.
- Retrieves the top 3 relevant document chunks.
- Generates context-grounded answers using Gemini.
- Displays retrieved chunks and their source filenames.
- Records retrieval details in JSON logs.

## 3. Technologies Used

- Python
- LangChain
- Google Gemini API
- Gemini Embedding Model
- ChromaDB
- LangChain Text Splitters
- Python Dotenv
- JSON

## 4. Project Structure

```text
Task-4-Maintenance-RAG-Assistant/
│
├── main.py
├── document_loader.py
├── chunking.py
├── embeddings.py
├── vector_store.py
├── retriever.py
├── llm_handler.py
├── test_loader.py
├── test_chunking.py
├── test_embeddings.py
├── test_vector_store.py
├── test_retriever.py
├── test_llm.py
│
├── documents/
│   ├── maintenance_manual.txt
│   ├── machine_safety.txt
│   └── troubleshooting.txt
│
├── vector_db/
│
├── logs/
│   └── retrieval_logs.json
│
├── requirements.txt
├── .env
└── README.md
```

## 5. Installation and Setup

### Step 1: Navigate to the project folder

```bash
cd Task-4-Maintenance-RAG-Assistant
```

### Step 2: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 3: Configure environment variables

Create a `.env` file:

```env
GEMINI_API_KEY=your_api_key_here
```

Do not share or commit your actual API key.

## 6. How to Run

### Step 1: Build the vector database

Run the ingestion script once when creating or rebuilding the knowledge base:

```bash
python test_vector_store.py
```

This loads documents, creates chunks, generates embeddings and stores them in ChromaDB.

### Step 2: Start the RAG assistant

```bash
python main.py
```

Enter a maintenance-related question.

### Step 3: View retrieval logs

Open:

```text
logs/retrieval_logs.json
```

The file contains user questions, retrieved chunks, source filenames, distance scores and generated answers.

## 7. Sample Input

```text
Why is the conveyor belt vibrating?
```

## 8. Sample Output

```text
Retrieved Documents:

Chunk 1
Source: troubleshooting.txt

If the conveyor belt vibrates, inspect belt tension.
Check roller alignment.
Inspect bearings and moving components.

Generated Answer:

Based on the provided context, inspect belt tension,
check roller alignment, and inspect bearings and
moving components.
```

## 9. Vector Database

Database: ChromaDB

Collection: maintenance_documents

Storage directory: vector_db/

The vector database stores text chunks, embeddings and source metadata.

## 10. Retrieval Logging

Each interaction records:

- Timestamp
- User query
- Retrieved text chunks
- Source document
- Distance score
- Generated response

## 11. Limitations

- The knowledge base contains a limited set of sample maintenance documents.
- Answer quality depends on document coverage and retrieval relevance.
- Gemini API availability and quota may affect response generation.
- Prompt instructions alone cannot guarantee that every generated answer is fully supported.
- Retrieval currently uses the top three chunks without a calibrated relevance threshold.

## 12. Future Improvements

- Support PDF and Word maintenance documents.
- Improve retrieval ranking and relevance filtering.
- Add document version management.
- Implement a web-based chat interface.
- Add automated RAG evaluation.
- Improve unsupported-question detection.
- Add authentication and access control.
