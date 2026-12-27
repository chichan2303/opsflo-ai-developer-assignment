
# Technology Trade-offs

## Task 1 – Intelligent Maintenance Agent

| Decision | Alternative | Reason |
|---|---|---|
| Gemini API | Local LLM | Easy integration and natural-language understanding |
| Pydantic | Manual validation | Structured response validation |
| SQLite | PostgreSQL | Lightweight local database |
| JSON | XML | Simple structured output format |

## Task 4 – Maintenance RAG Assistant

| Decision | Alternative | Reason |
|---|---|---|
| LangChain | Custom implementation | Simplifies document processing and retrieval |
| ChromaDB | Pinecone | Local vector storage |
| Gemini embeddings | Local embedding model | API-based embedding generation |
| Recursive character splitting | Fixed sentence splitting | Preserves useful text context |
| Top-3 retrieval | Retrieving all chunks | Limits the context sent to the LLM |

## Overall Trade-offs

The selected technologies provide a practical and relatively lightweight implementation suitable for an internship assessment.

However, the applications depend on external Gemini API availability and are not yet designed for large-scale production workloads.
