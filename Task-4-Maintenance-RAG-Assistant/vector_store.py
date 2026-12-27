
import os
from langchain_chroma import Chroma

from embeddings import get_embedding_model


# Vector database directory
VECTOR_DB_DIRECTORY = "vector_db"

# Collection name
COLLECTION_NAME = "maintenance_documents"


def create_vector_store(chunks):

    # Initialize embedding model
    embedding_model = get_embedding_model()

    # Create ChromaDB vector store
    vector_store = Chroma.from_documents(
        documents=chunks,
        embedding=embedding_model,
        collection_name=COLLECTION_NAME,
        persist_directory=VECTOR_DB_DIRECTORY
    )

    print("\nEmbeddings successfully stored in ChromaDB!")

    return vector_store


def load_vector_store():

    # Initialize embedding model
    embedding_model = get_embedding_model()

    # Load existing vector database
    if not os.path.exists(VECTOR_DB_DIRECTORY):
        raise FileNotFoundError("Vector database not found. Run ingestion first.")

    vector_store = Chroma(
        collection_name=COLLECTION_NAME,
        embedding_function=embedding_model,
        persist_directory=VECTOR_DB_DIRECTORY
    )

    return vector_store
