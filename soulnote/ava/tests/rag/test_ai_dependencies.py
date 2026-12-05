print("----- Test started -----\n")
print("Importing Libraries.....")

import numpy as np
import faiss
import torch

from sentence_transformers import SentenceTransformer
from pathlib import Path

BASE_DIR = Path(Path.cwd()).resolve().parent.parent

sbert_path = Path.joinpath(BASE_DIR, 'models/rag/sbert_model').as_posix()

print("NumPy:", np.__version__)
print("FAISS:", faiss.__version__)
print("PyTorch:", torch.__version__)

print("----- Import success! -----\n")
print("-----  Loading Model! -----")
model = SentenceTransformer(sbert_path)

sentences = [
    "I feel lonely today.",
    "I sometimes feel disconnected from people.",
    "The weather is beautiful today."
]

query="Lately I've been engulfed in pain and sorrow!"

embeddings = model.encode(sentences)
query_embeddings = model.encode(query)

print("Embedding shape:", embeddings.shape)

index = faiss.IndexFlatL2(embeddings.shape[1])
index.add(np.asarray(embeddings, dtype="float32"))

distances, indices = index.search(
    np.asarray([query_embeddings], dtype="float32"),
    2
)

print(f"\n\nClosest matches:\n{sentences[indices[0][0]]}\n{sentences[indices[0][1]]}")
print("Distances:", distances)

print("AI dependencies are working.")
