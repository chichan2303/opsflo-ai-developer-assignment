
import os
import streamlit as st
from dotenv import load_dotenv

# Load local .env file
load_dotenv()

# Load API key from Streamlit Cloud secrets
try:
    if "GEMINI_API_KEY" in st.secrets:
        os.environ["GEMINI_API_KEY"] = st.secrets["GEMINI_API_KEY"]
except Exception:
    pass

# Import existing project modules after setting API key
from document_loader import load_documents
from chunking import split_documents
from vector_store import create_vector_store
from retriever import retrieve_documents
from llm_handler import generate_answer


st.set_page_config(
    page_title="Maintenance RAG Assistant",
    page_icon="⚙️",
    layout="wide"
)

st.title("⚙️ Intelligent Maintenance RAG Assistant")

st.write(
    "Ask questions about industrial machine maintenance. "
    "Answers are generated using the maintenance documents."
)

st.divider()


@st.cache_resource
def initialize_knowledge_base():

    # Reuse an existing vector database if available
    if (
        os.path.isdir("vector_db")
        and os.listdir("vector_db")
    ):
        from vector_store import load_vector_store
        return load_vector_store()

    # Build vector database on first deployment
    documents = load_documents()
    chunks = split_documents(documents)
    return create_vector_store(chunks)


question = st.text_area(
    "Enter your maintenance question:",
    placeholder="Example: Why is the conveyor belt vibrating?"
)

if st.button("Get Answer", type="primary"):

    if not question.strip():
        st.warning("Please enter a question.")

    else:
        try:
            with st.spinner("Searching maintenance documents..."):

                initialize_knowledge_base()

                retrieved_chunks = retrieve_documents(
                    question,
                    k=3
                )

                answer = generate_answer(
                    question,
                    retrieved_chunks
                )

            st.subheader("AI Generated Answer")
            st.write(answer)

            st.divider()

            st.subheader("Retrieved Knowledge Base Chunks")

            if retrieved_chunks:
                for index, chunk in enumerate(
                    retrieved_chunks, start=1
                ):
                    with st.expander(
                        f"Retrieved Chunk {index} - {chunk['source']}"
                    ):
                        st.write(chunk["content"])
                        st.caption(
                            f"Distance score: {chunk['score']:.4f}"
                        )
            else:
                st.info("No relevant documents were retrieved.")

        except Exception as error:
            st.error(f"An error occurred: {error}")

st.divider()

st.caption(
    "Powered by Gemini, LangChain and ChromaDB"
)
