
from document_loader import load_documents
from chunking import split_documents
from vector_store import create_vector_store


# Step 1: Load documents
documents = load_documents()

# Step 2: Split documents
chunks = split_documents(documents)

# Step 3: Store chunks and embeddings
vector_store = create_vector_store(chunks)

# Step 4: Check stored records
count = vector_store._collection.count()

print("\nTotal records stored in ChromaDB:", count)
