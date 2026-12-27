
from vector_store import load_vector_store


def retrieve_documents(query, k=3):

    # Load existing vector database
    vector_store = load_vector_store()

    # Search for relevant document chunks
    results = vector_store.similarity_search_with_score(
        query,
        k=k
    )

    retrieved_chunks = []

    for document, score in results:

        retrieved_chunks.append({
            "content": document.page_content,
            "source": document.metadata.get("source", "Unknown"),
            "score": score
        })

    return retrieved_chunks
