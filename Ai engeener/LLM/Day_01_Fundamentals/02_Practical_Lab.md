# 🧪 DAY 1: Practical Lab — Temperature, Tokens & Finish Reasons

---

## 🎯 Lab Objective

Write and execute a Python script (`src/day1_fundamentals.py`) that tests:
1. **System Instructions** and prompt formatting.
2. **Temperature variation**: Low (`0.0`) vs. High (`1.0`).
3. **Token usage inspection**: Logging `prompt_token_count`, `candidates_token_count`, and `total_token_count`.
4. **Finish Reason inspection**: Observing normal completion (`STOP`) vs truncation (`MAX_TOKENS`).

---

## 💻 Code Snippet (`src/day1_fundamentals.py`)

```python
from google.genai import types
from src.clients import gemini_client

MODEL_NAME = "gemini-3.5-flash-lite"

# 1. System Instruction & Prompt Setup
system_instruction = (
    "You are a strict, concise movie ticket support assistant. "
    "Rules: Keep answers under 2 sentences. Be direct."
)
prompt = "What should I do if I missed my movie showtime?"

# 2. Low Temperature Config (0.0)
config_low = types.GenerateContentConfig(
    system_instruction=system_instruction,
    temperature=0.0,
    max_output_tokens=100,
)

response_low = gemini_client.models.generate_content(
    model=MODEL_NAME,
    contents=prompt,
    config=config_low
)

# 3. Truncation Test Config (max_output_tokens=15)
config_trunc = types.GenerateContentConfig(
    system_instruction="Explain the plot of Inception in detail.",
    max_output_tokens=15,
)

response_trunc = gemini_client.models.generate_content(
    model=MODEL_NAME,
    contents="Explain Inception.",
    config=config_trunc
)
```

---

## 🚀 Execution Command

Run in terminal:
```powershell
python -m src.day1_fundamentals
```

---

## 📊 Actual Expected Terminal Output

```text
==================================================
🚀 DAY 1: LLM API Fundamentals & Experiments
==================================================

--- Experiment 1A: Low Temperature (0.0 - Deterministic) ---
Response:
Please visit the theater box office immediately to see if you can be accommodated for a later screening. Refunds and exchanges are generally not permitted after the showtime has passed.

📊 Token Usage: Prompt Tokens=37, Candidate Tokens=33, Total=70
🏁 Finish Reason: FinishReason.STOP

-------------------------------------------------------------
--- Experiment 1B: High Temperature (1.0 - Creative) ---
Response:
Go to the theater box office immediately to check if you can be accommodated for a later screening. Refunds and exchanges depend on the theater's specific policy.

📊 Token Usage: Prompt Tokens=37, Candidate Tokens=31, Total=68

-------------------------------------------------------------
--- Experiment 2: Truncation Test (max_output_tokens=15) ---
Response (Truncated):
Christopher Nolan’s *Inception* (20
🏁 Finish Reason: FinishReason.MAX_TOKENS (Expected MAX_TOKENS cutoff)
```

---

## 💡 Key Takeaways from Output

1. **Deterministic vs Creative**: Temperature 0.0 produced a direct, formal answer. Temperature 1.0 chose different word patterns.
2. **Token Metadata**: Every response gives exact input (37 tokens) and output (31-33 tokens) counts.
3. **Finish Reason Safety**: When `max_output_tokens=15` was passed, the response cut off mid-word (`Inception* (20`), and `finish_reason` changed from `STOP` to `MAX_TOKENS`.
