import numpy as np
import faiss
import torch

from sentence_transformers import SentenceTransformer

print("NumPy:", np.__version__)
print("FAISS:", faiss.__version__)
print("PyTorch:", torch.__version__)

model = SentenceTransformer("all-MiniLM-L6-v2")

sentences = [
    "I feel lonely today.",
    "I sometimes feel disconnected from people.",
    "The weather is beautiful today."
]

embeddings = model.encode(sentences)

print("Embedding shape:", embeddings.shape)

index = faiss.IndexFlatL2(embeddings.shape[1])
index.add(np.asarray(embeddings, dtype="float32"))

distances, indices = index.search(
    np.asarray([embeddings[0]], dtype="float32"),
    2
)

print("Closest matches:", indices)
print("Distances:", distances)

print("AI dependencies are working.")
