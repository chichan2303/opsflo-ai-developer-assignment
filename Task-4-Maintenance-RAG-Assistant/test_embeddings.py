
from embeddings import get_embedding_model


# Initialize embedding model
embedding_model = get_embedding_model()

# Sample maintenance text
text = "The conveyor belt is vibrating unusually."

# Generate embedding
vector = embedding_model.embed_query(text)

# Display results
print("\nEmbedding generated successfully!")

print("\nVector dimensions:", len(vector))

print("\nFirst 10 values:")
print(vector[:10])
