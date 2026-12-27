
import os
from pathlib import Path

import streamlit as st
from dotenv import load_dotenv

# --------------------------------------------------
# 1. Set project directory
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent
os.chdir(BASE_DIR)

# --------------------------------------------------
# 2. Load environment variables and Streamlit secrets
# --------------------------------------------------

load_dotenv(BASE_DIR / ".env")

try:
    if "API_KEY" in st.secrets:
        os.environ["API_KEY"] = st.secrets["API_KEY"]

    if "GEMINI_API_KEY" in st.secrets:
        os.environ["GEMINI_API_KEY"] = st.secrets["GEMINI_API_KEY"]

except Exception:
    pass

# --------------------------------------------------
# 3. Import existing project modules
# --------------------------------------------------

from document_loader import load_documents
from chunking import split_documents
from vector_store import create_vector_store
from retriever import retrieve_documents
from llm_handler import generate_answer


# --------------------------------------------------
# 4. Streamlit page configuration
# --------------------------------------------------

st.set_page_config(
    page_title="Maintenance RAG Assistant",
    page_icon="⚙️",
    layout="wide"
)

st.title("⚙️ Intelligent Maintenance RAG Assistant")

st.write(
    "Ask questions about industrial machine maintenance. "
    "Answers are generated using your maintenance knowledge base."
)

st.divider()


# --------------------------------------------------
# 5. Initialize knowledge base
# --------------------------------------------------

@st.cache_resource
def initialize_knowledge_base():

    documents_path = BASE_DIR / "documents"
    vector_db_path = BASE_DIR / "vector_db"

    # Check whether documents folder exists
    if not documents_path.exists():
        raise FileNotFoundError(
            f"Documents folder not found: {documents_path}"
        )

    # Reuse existing vector database
    if vector_db_path.exists() and any(vector_db_path.iterdir()):

        from vector_store import load_vector_store

        return load_vector_store()

    # Build vector database if it does not exist
    documents = load_documents()

    if not documents:
        raise ValueError(
            "No documents found in the documents folder."
        )

    chunks = split_documents(documents)

    if not chunks:
        raise ValueError(
            "No document chunks were generated."
        )

    vector_store = create_vector_store(chunks)

    return vector_store


# --------------------------------------------------
# 6. User question
# --------------------------------------------------

question = st.text_area(
    "Enter your maintenance question:",
    placeholder="Example: Why is the conveyor belt vibrating?",
    height=100
)


# --------------------------------------------------
# 7. Generate answer
# --------------------------------------------------

if st.button("Get Answer", type="primary"):

    if not question.strip():

        st.warning("Please enter a maintenance question.")

    else:

        try:

            with st.spinner("Loading maintenance knowledge base..."):

                initialize_knowledge_base()

            with st.spinner("Searching documents and generating answer..."):

                retrieved_chunks = retrieve_documents(
                    question,
                    k=3
                )

                answer = generate_answer(
                    question,
                    retrieved_chunks
                )

            # Display generated answer
            st.subheader("AI Generated Answer")
            st.write(answer)

            st.divider()

            # Display retrieved chunks
            st.subheader("Retrieved Knowledge Base Chunks")

            if retrieved_chunks:

                for index, chunk in enumerate(
                    retrieved_chunks,
                    start=1
                ):

                    source = chunk.get("source", "Unknown")
                    content = chunk.get("content", "")
                    score = chunk.get("score")

                    with st.expander(
                        f"Retrieved Chunk {index} - {source}"
                    ):

                        st.write(content)

                        if score is not None:
                            st.caption(
                                f"Distance score: {score:.4f}"
                            )

            else:

                st.info(
                    "No relevant documents were retrieved."
                )

        except Exception as error:

            st.error(
                f"An error occurred: {error}"
            )

            st.info(
                "Please check the application configuration "
                "and deployment logs."
            )


# --------------------------------------------------
# 8. Footer
# --------------------------------------------------

st.divider()

st.caption(
    "Powered by Gemini, LangChain and ChromaDB"
)
