
import json
import os
from datetime import datetime

from retriever import retrieve_documents
from llm_handler import generate_answer


# Log file path
LOG_FILE = "logs/retrieval_logs.json"


def save_retrieval_log(query, retrieved_chunks, answer):

    # Create logs directory if it does not exist
    os.makedirs("logs", exist_ok=True)

    # Prepare log information
    log_data = {
        "timestamp": datetime.now().isoformat(),
        "user_query": query,
        "retrieved_chunks": retrieved_chunks,
        "generated_answer": answer
    }

    # Load existing logs
    if os.path.exists(LOG_FILE):

        try:
            with open(LOG_FILE, "r", encoding="utf-8") as file:
                logs = json.load(file)

            if not isinstance(logs, list):
                logs = []

        except (json.JSONDecodeError, OSError):
            logs = []

    else:
        logs = []

    # Add new log
    logs.append(log_data)

    # Save logs
    with open(LOG_FILE, "w", encoding="utf-8") as file:
        json.dump(logs, file, indent=4)

    print("\nRetrieval log saved successfully!")


def main():

    print("\n===================================")
    print("   MAINTENANCE RAG ASSISTANT")
    print("===================================")

    query = input("\nEnter your maintenance question: ").strip()

    if not query:
        print("Question cannot be empty.")
        return

    # Retrieve relevant documents
    print("\nSearching maintenance knowledge base...")

    retrieved_chunks = retrieve_documents(query, k=3)

    # Display retrieved chunks
    print("\nRetrieved Documents:")

    if not retrieved_chunks:
        print("No relevant documents found.")

    for index, chunk in enumerate(retrieved_chunks, start=1):

        print(f"\nChunk {index}")
        print("Source:", chunk["source"])
        print("Distance Score:", chunk["score"])
        print("Content:", chunk["content"])

    # Generate answer
    print("\nGenerating answer using Gemini AI...")

    answer = generate_answer(query, retrieved_chunks)

    print("\nGenerated Answer:")
    print(answer)

    # Save retrieval logs
    save_retrieval_log(query, retrieved_chunks, answer)


if __name__ == "__main__":
    main()
