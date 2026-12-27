
from langchain_text_splitters import RecursiveCharacterTextSplitter


def split_documents(documents):

    # Initialize text splitter
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=300,
        chunk_overlap=50,
        separators=["\n\n", "\n", " ", ""]
    )

    # Split documents into smaller chunks
    chunks = text_splitter.split_documents(documents)

    print(f"\nTotal chunks created: {len(chunks)}")

    return chunks
