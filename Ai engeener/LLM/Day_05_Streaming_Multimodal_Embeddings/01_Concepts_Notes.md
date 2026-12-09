# 🔵 DAY 5: Streaming, Multimodal & Embeddings — Study Notes

## 1. Streaming Responses (`generate_content_stream`)

Traditional API calls wait for the full response to finish before returning text to the backend.

### Benefits of Streaming:
* **Perceived Latency**: The user sees the first token within 200ms instead of waiting 3–5 seconds for the full paragraph.
* **FastAPI Server-Sent Events (SSE)**: Enables streaming responses directly to a web frontend.

```python
response_stream = gemini_client.models.generate_content_stream(
    model="gemini-3.5-flash-lite",
    contents="Explain quantum computing simply."
)

for chunk in response_stream:
    print(chunk.text, end="", flush=True)

2. What is SSE?

SSE = Server-Sent Events.

It's a way for a server to continuously send updates/data to a client over an HTTP connection.

Think of it like this:

Browser
   ↑
   │  "Hello"
   │
   │  "How can"
   │
   │  "I help?"
   │
Server

The connection stays open while the server keeps sending events.

Why is SSE useful for LLMs?

Because an LLM generates text progressively.

So your FastAPI server can receive chunks from Gemini and immediately send them to the frontend.

Gemini
   ↓
FastAPI
   ↓
SSE stream
   ↓
React frontend
   ↓
User sees text appearing
```

---

## 2. Multimodal Vision Requests (Text + Images)

Multimodal models process pixel data directly alongside text.

### Common Backend Use Cases:
* Receipt / Ticket OCR data extraction.
* UI error screenshot diagnosis.
* Visual document processing.

```python
from PIL import Image

img = Image.open("ticket.png")
response = gemini_client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=[img, "Extract movie title and showtime."]
)
```

---

## 3. Text Embeddings & Cosine Similarity

### What is an Embedding?
An embedding converts a text string into a mathematical vector (e.g., 768 float values).

* **Model**: `gemini-embedding-001` via `client.models.embed_content()`.
* **Cosine Similarity**: Measures the angle between two vectors in multi-dimensional space.
  * Score near `1.0`: High semantic similarity (*"cancel ticket"* vs *"get refund"*).
  * Score near `0.0`: Unrelated (*"cancel ticket"* vs *"capital of France"*).

```python
res1 = gemini_client.models.embed_content(model="text-embedding-004", contents="Cancel ticket")
res2 = gemini_client.models.embed_content(model="text-embedding-004", contents="Get refund")

vec1 = res1.embedding.values
vec2 = res2.embedding.values
```

7. How Embeddings Work in a Real Application

Imagine you have 10,000 support documents.

First, you create embeddings for them:

Document 1
   ↓
Embedding
   ↓
[0.12, 0.43, ...]

Document 2
   ↓
Embedding
   ↓
[0.89, 0.21, ...]

Document 3
   ↓
Embedding
   ↓
[0.15, 0.72, ...]

You store these vectors in a vector database.

Examples include:

PostgreSQL + pgvector
Pinecone
Qdrant
Weaviate

Then the user asks:

"I want to cancel my booking"

You create an embedding for that question:

User question
     ↓
Embedding
     ↓
[0.14, 0.41, ...]

Then search for documents whose vectors are most similar.

User embedding
      ↓
Vector search
      ↓
┌─────────────────────────────┐
│ Cancellation policy         │ ← highly similar
│ Refund policy               │ ← similar
│ Password reset              │ ← not similar
└─────────────────────────────┘

Then you give the relevant documents to the LLM.

User question
      +
Relevant documents
      ↓
     LLM
      ↓
Final answer

This is a major foundation of RAG (Retrieval-Augmented Generation).

8. Vector Model vs Generation Model

This distinction is very important for LLM API interviews.

Generation model

Used to generate content.

For example:

User:
"Explain ticket cancellation."

        ↓

Generation Model

        ↓

"To cancel your ticket..."

Its job:

Understand input → generate output

Embedding model

Used to convert information into vectors.

"Ticket cancellation policy"
             ↓
      Embedding model
             ↓
[0.21, -0.14, 0.72, ...]

Its job:

Text → vector representation

It isn't primarily used to write your final answer.

Generation vs Embedding
	Generation Model	Embedding Model
Purpose	Generate answers	Represent meaning
Input	Prompt	Text/content
Output	Text	Numbers/vector
Example use	Chatbot	Semantic search
Writes answer?	✅ Yes	❌ No
Used in RAG?	✅	✅