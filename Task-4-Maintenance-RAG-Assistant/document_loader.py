
import os
from langchain_core.documents import Document


# Path to the documents folder
DOCUMENTS_FOLDER = "documents"


def load_documents():

    documents = []

    # Check whether documents folder exists
    if not os.path.exists(DOCUMENTS_FOLDER):
        raise FileNotFoundError(
            f"Documents folder not found: {DOCUMENTS_FOLDER}"
        )

    # Read all text files
    for filename in os.listdir(DOCUMENTS_FOLDER):

        if filename.endswith(".txt"):

            file_path = os.path.join(
                DOCUMENTS_FOLDER,
                filename
            )

            with open(
                file_path,
                "r",
                encoding="utf-8"
            ) as file:

                content = file.read()

                # Create LangChain Document
                document = Document(
                    page_content=content,
                    metadata={"source": filename}
                )

                documents.append(document)

    if not documents:
        raise ValueError("No text documents found.")

    print(f"\nSuccessfully loaded {len(documents)} documents.")

    return documents
