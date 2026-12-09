2# 🧪 DAY 5: Practical Lab — Streaming, Image Analysis & Embeddings

---

## 🎯 Lab Objective

Build a script (`src/day5_streaming_multimodal_embeddings.py`) that demonstrates:
1. Real-time token streaming to the console via `generate_content_stream`.
2. Synthetic ticket image generation & multimodal information extraction.
3. Generating text embeddings via `text-embedding-004` and calculating Cosine Similarity.

---

## 💻 Code Architecture (`src/day5_streaming_multimodal_embeddings.py`)

```python
# 1. Streaming
response_stream = gemini_client.models.generate_content_stream(
    model="gemini-3.5-flash-lite",
    contents="Explain popcorn history."
)

# 2. Multimodal Vision
response = gemini_client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=[ticket_img, "Extract movie title and booking ref."]
)

# 3. Vector Embeddings
res = gemini_client.models.embed_content(
    model="text-embedding-004",
    contents="How do I cancel my ticket?"
)
```

---

## 🚀 How to Run

Execute in your terminal:
```powershell
python -m src.day5_streaming_multimodal_embeddings
```

---

## 📊 Expected Output Highlights

```text
==================================================
🚀 DAY 5: Streaming, Multimodal & Embeddings
==================================================

--- Experiment 1: Real-Time Token Streaming ---
🤖 Streaming Tokens Live: 
Movie theater popcorn became popular during the Great Depression...

-----------------------------------------------------------------
--- Experiment 2: Multimodal Image Analysis ---
🎨 Generating synthetic movie ticket image...
🤖 Gemini Vision Output:
• Movie Title: Avatar 3 (3D)
• Booking Ref: BK-9988
• Seat Number: H-14

-----------------------------------------------------------------
--- Experiment 3: Text Embeddings & Cosine Similarity ---
⚙️ Generating vector embeddings via gemini-embedding-001...
  • Vector 1 Length: 3072 dimensions (Sample: [-0.020702887, 0.0030093712, -0.021856979]...)

📊 Cosine Similarity Results:
  • Sim(Query 1 'Cancel ticket', Query 2 'Get refund'): 0.6740  (High Similarity! ✅)   
  • Sim(Query 1 'Cancel ticket', Query 3 'France capital'): 0.4490  (Low Similarity! ❌)
```
