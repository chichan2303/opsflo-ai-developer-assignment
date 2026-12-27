
from retriever import retrieve_documents
from llm_handler import generate_answer


# User question
query = "Why is the conveyor belt vibrating?"

# Retrieve relevant chunks
retrieved_chunks = retrieve_documents(query, k=3)

# Generate answer using Gemini
answer = generate_answer(query, retrieved_chunks)

print("\nUser Question:")
print(query)

print("\nGenerated Answer:")
print(answer)
