
from retriever import retrieve_documents


# User query
query = "Why is the conveyor belt vibrating?"

# Retrieve relevant chunks
results = retrieve_documents(query, k=3)

print("\nUser Question:")
print(query)

print("\nRetrieved Documents:")

if not results:
    print("No relevant documents found.")

else:
    for index, result in enumerate(results, start=1):

        print(f"\nChunk {index}")
        print("Source:", result["source"])
        print("Similarity Score:", result["score"])
        print("Content:", result["content"])
