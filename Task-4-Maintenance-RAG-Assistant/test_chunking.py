
from document_loader import load_documents
from chunking import split_documents


# Load maintenance documents
documents = load_documents()

# Split documents into chunks
chunks = split_documents(documents)

# Display chunk information
print("\nChunk Details:")

for index, chunk in enumerate(chunks, start=1):

    print(f"\nChunk {index}")
    print("Source:", chunk.metadata["source"])
    print("Content:", chunk.page_content)
