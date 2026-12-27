
# OpsFlo AI Developer Intern – Technical Assessment

## Project Overview

This repository contains my implementation of the OpsFlo AI Developer Intern Technical Assessment.

Two tasks have been implemented:

1. Task 1 – Intelligent Maintenance Agent
2. Task 4 – Retrieval-Based AI Assistant (RAG Basics)

## Selected Tasks

### Task 1 – Intelligent Maintenance Agent

An AI-powered application that:
- Accepts natural-language maintenance complaints.
- Classifies issues into Electrical, Mechanical, Sensor or Unknown.
- Assigns Low, Medium or High priority.
- Validates AI responses using Pydantic.
- Generates structured JSON output.
- Stores complaint records in SQLite.

### Task 4 – Maintenance RAG Assistant

A document-based AI assistant that:
- Loads maintenance-related documents.
- Splits documents into smaller chunks.
- Generates embeddings using Gemini.
- Stores embeddings in ChromaDB.
- Retrieves relevant information using semantic search.
- Generates answers using retrieved context.
- Logs retrieved chunks, source documents and generated answers.

## Technologies Used

- Python
- Google Gemini API
- LangChain
- ChromaDB
- Pydantic
- SQLite
- JSON
- Python Dotenv

## Project Structure

```text
OpsFlo-AI-Developer-Assignment/
│
├── Task-1-Intelligent-Maintenance-Agent/
│
├── Task-4-Maintenance-RAG-Assistant/
│
├── Technical-Documentation/
│   ├── assumptions.md
│   ├── tradeoffs.md
│   ├── production_improvements.md
│   └── architecture.md
│
├── .gitignore
└── README.md
```

## Setup Instructions

1. Clone the repository.
2. Create and activate a Python virtual environment.
3. Install the dependencies listed in the respective task requirements files.
4. Configure the Gemini API key in the relevant `.env` files.

## Running the Applications

Refer to the README files inside each task folder for individual setup and execution instructions.

## Documentation

Technical documentation is available in the `Technical-Documentation` folder.

It includes:
- Implementation assumptions.
- Technology trade-offs.
- Potential production improvements.
- System architecture.

## Security

API keys and environment configuration files are excluded from version control.

## Conclusion

This project demonstrates practical implementation of AI-powered maintenance complaint classification and retrieval-augmented generation using Python and modern AI technologies.
