
# Assumptions

## Task 1 – Intelligent Maintenance Agent

1. Maintenance complaints are classified into Electrical, Mechanical, Sensor or Unknown.
2. Priority is assigned as Low, Medium or High based on the reported severity and operational impact.
3. Gemini AI is used to interpret natural-language complaints.
4. Pydantic validates the classification response.
5. SQLite is sufficient for this assignment demonstration.
6. The application processes one complaint per execution.

## Task 4 – Maintenance RAG Assistant

1. The knowledge base contains three sample maintenance documents.
2. Text documents are used as the initial knowledge source.
3. Documents are divided into chunks using a chunk size of 300 and overlap of 50 characters.
4. Gemini embeddings are used for semantic search.
5. ChromaDB stores document embeddings and metadata locally.
6. The retriever returns the three closest matching chunks.
7. Retrieved documents are treated as the source of information for answer generation.
8. The assistant should indicate when the available context does not provide sufficient information.
