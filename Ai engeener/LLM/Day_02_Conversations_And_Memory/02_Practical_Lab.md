# 🧪 DAY 2: Practical Lab — Multi-turn Chat & 10-Message Summarization

---

## 🎯 Lab Objective

Build a 12-turn simulated movie support chat (`src/day2_chat_memory.py`) that:
1. Maintains stateful history (`user` and `model` roles).
2. Triggers an automatic **LLM Summarization** when history reaches 10 messages.
3. Verifies that user facts (Booking ID `MOV-9921`, Movie `Inception`) are remembered in Turn 11 & Turn 12 *even after history was trimmed*.

---

## 💻 Code Architecture (`src/day2_chat_memory.py`)

```python
def summarize_history(history_messages: list) -> str:
    prompt = (
        "Summarize the key facts from this customer support chat in under 3 bullet points:\n\n"
        f"{formatted_history_text}"
    )
    response = gemini_client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )
    return response.text.strip()
```

---

## 🚀 How to Run

Execute in your terminal:
```powershell
python -m src.day2_chat_memory
```

---

## 📊 Expected Output Highlights

1. Turns 1 to 5 process normally.
2. At Turn 5 (10 total messages in history), the script prints:
   ```text
   🧹 [MEMORY MANAGEMENT] History reached 10 messages! Summarizing older context...
   📝 Generated Summary:
   - User: Alex, Booking ID: MOV-9921
   - Movie: Inception tonight at 8 PM (2 VIP tickets)
   ```
3. Turns 11 & 12 verify memory retention:
   - **User**: *"What was my booking ID again?"*
   - **Assistant**: *"Your booking ID is MOV-9921."* (Successfully answered from summary!)
