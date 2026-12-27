
from document_loader import load_documents


documents = load_documents()

print("\nLoaded Document Details:")

for index, document in enumerate(documents, start=1):

    print(f"\nDocument {index}")
    print("Source:", document.metadata["source"])
    print("Content:")
    print(document.page_content)
