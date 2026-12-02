# SoulNote — AI Architecture

This document describes the artificial intelligence components behind SoulNote, particularly Ava, the AI companion.

The goal is to give Ava the ability to understand the context of a user's diary entries, retrieve relevant memories, and generate responses that are informed by previous interactions.

## 1. AI Overview

SoulNote's AI system is built around three main capabilities:

- **Language generation:** Ava communicates with users through a language model.
- **Semantic retrieval:** Ava can search for relevant information from previous diary entries and conversations.
- **Contextual memory:** Retrieved information can provide context for future interactions.

The system is designed to combine language models with information retrieval rather than relying entirely on the language model's conversation context.

## 2. Technology Stack

| Technology | Purpose |
|---|---|
| PyTorch | Deep learning framework used by the embedding models |
| Sentence Transformers | Generates semantic embeddings from text |
| FAISS CPU | Efficient similarity search over stored vectors |
| NumPy | Numerical operations and vector handling |
| Hugging Face Hub | Downloads and manages pretrained models |
| Gemma | Language model used for Ava's responses |
| Django | Manages users, diary entries, conversations, and application data |

Some components are still under development and are not necessarily integrated into the current application.

## 3. Retrieval-Augmented Generation (RAG)

Retrieval-Augmented Generation allows a language model to use relevant external information when generating a response.

Instead of relying only on information in its current prompt, Ava can retrieve relevant diary entries and memories before generating an answer.

### How the pipeline works

1. **Data collection:** Retrieve diary entries and other approved memory sources.
2. **Preprocessing:** Clean and divide text into manageable chunks.
3. **Embedding generation:** Use a Sentence Transformer model to convert each chunk into a numerical vector.
4. **Vector indexing:** Store the vectors in a FAISS index.
5. **Query embedding:** Convert the user's current message into a vector.
6. **Similarity search:** Search FAISS for relevant stored chunks.
7. **Context construction:** Combine the retrieved information with the current conversation.
8. **Response generation:** Send the context to Ava's language model.

### Simplified architecture

```text
                 User's Diary Entries
                          |
                          v
                    Preprocessing
                          |
                          v
                    Text Chunking
                          |
                          v
                Sentence Transformer
                          |
                          v
                  Vector Embeddings
                          |
                          v
                      FAISS
                   Vector Index
                          |
                          |
User Message --> Query Embedding
                          |
                          v
                  Similarity Search
                          |
                          v
                  Retrieved Memories
                          |
                          v
                 Context Construction
                          |
                          v
                   Ava Language Model
                          |
                          v
                       Response
```

## 4. Semantic Embeddings — Sentence Transformers

Sentence Transformers provides models that transform sentences and paragraphs into dense numerical representations called embeddings.

These embeddings allow SoulNote to compare the meaning of different pieces of text.

For example:

- "I feel isolated from everyone."
- "Sometimes I feel like nobody understands me."

Although the wording differs, their semantic representations may be relatively close.

A model such as `all-MiniLM-L6-v2` can be used to generate these embeddings.

```python
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")

sentences = [
    "I feel isolated from everyone.",
    "Sometimes I feel like nobody understands me."
]

embeddings = model.encode(sentences)

print(embeddings.shape)
```

The resulting vectors can be stored and searched using FAISS.

## 5. Vector Search — FAISS

FAISS (Facebook AI Similarity Search) is a library for efficient similarity search and clustering of dense vectors.

SoulNote can use FAISS to find diary entries or memory chunks that are semantically related to a user's current message.

The initial implementation will use **FAISS CPU**.

FAISS handles vector indexing and similarity search. It does not generate embeddings or understand diary entries by itself.

## 6. Memory and Context

Ava's memory system is intended to distinguish between:

- Current conversation context.
- Previous conversations.
- Diary entries.
- Persistent user memories.
- Retrieved information relevant to the current interaction.

Retrieved memories should retain useful metadata, such as their source and creation date.

Memory retrieval must also respect user boundaries. A user's retrieval process must never expose another user's diary entries or conversations.

## 7. Future Research — Belief and Uncertainty

An additional research direction is to explore Bayesian reasoning and probabilistic inference.

The intention is to investigate whether Ava can maintain revisable beliefs about information gathered from conversations and diary entries.

Potential capabilities include:

- Tracking hypotheses rather than treating every inference as fact.
- Recording supporting and contradictory evidence.
- Assigning and updating confidence using a defined probabilistic method.
- Accounting for how information changes over time.
- Communicating uncertainty when interpreting a user's experiences.

This is an experimental direction, not a claim that the current language model has a calibrated belief system.

## 8. Privacy and Data Isolation

Ava's retrieval system must respect SoulNote's privacy model.

Important requirements include:

- Retrieve only information belonging to the authenticated user.
- Preserve the source of retrieved information.
- Avoid exposing sensitive diary content unnecessarily.
- Protect stored vector indexes and associated metadata.
- Provide a way to manage or delete persistent memories.
- Avoid sending unnecessary personal information to external inference services.

A vector database is not automatically private simply because it stores numerical embeddings. Embeddings and their associated metadata must also be treated as potentially sensitive user data.

## 9. Development Status

The AI architecture is being developed incrementally.

| Feature | Status |
|---|---|
| Ava language-model integration | Existing integration |
| Conversation persistence | Existing Django models |
| Sentence Transformer embeddings | Planned |
| FAISS vector indexing | Planned |
| RAG retrieval pipeline | Planned |
| Persistent semantic memory | Planned |
| Memory relevance and ranking | Planned |
| Bayesian belief and uncertainty research | Experimental |

The implementation status should be updated as each feature is integrated and tested.
