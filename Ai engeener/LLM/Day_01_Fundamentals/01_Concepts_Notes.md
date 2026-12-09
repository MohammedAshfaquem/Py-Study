# 🟢 DAY 1: LLM API Fundamentals — Study Notes

---

## 1. What is an LLM API?

LLM stands for Large Language Model.
it  is a cloud service that accepts input text (and context), processes it through a predictive model, and returns generated response text.

```text
[Your Python Backend] ─────(API Request: Prompt + Config)─────► [LLM Model]
[Your Python Backend] ◄────(API Response: Text + Metadata)──── [LLM Model]
```

Unlike traditional CRUD APIs, an LLM API does not return static database rows—it generates new tokens dynamically based on your instructions.

---

## 2. Provider vs. Model

* **Provider**: The cloud company hosting the infrastructure (e.g. Google Cloud, OpenAI, Anthropic).
* **Model**: The specific model family and size (e.g., `gemini-3.5-flash-lite`, `gemini-2.5-pro`).
* **API Key**: The secret token passed in headers/environment variables to authenticate your backend.

---

## 3. The 4 Message Roles
When sending context to an LLM API, messages are assigned roles:

System → Tells the AI what rules to follow.
User → The question or request from the human.
Assistant/Model → The answer given by the AI.
Tool → Gets information or performs an action outside the AI, like checking a database.

---

## 4. Tokens (The Core Metric)

* **What is a Token?** A token is a sub-word chunk (~4 characters or 0.75 words in English).
* **Input Tokens (`prompt_token_count`)**: Tokens in system prompt + context + user message.
* **Output Tokens (`candidates_token_count`)**: Tokens generated in the response text.
* **Total Tokens**: `Input Tokens + Output Tokens`.
* **Context Window**: Maximum total tokens allowed in one request.

> 💰 **Cost Rule**: LLM provider pricing is based per 1 Million tokens.

---

## 5. Key Generation Hyperparameters

A. Temperature 🌡️

Temperature controls how creative or random the AI's answer is.

Low temperature (0–0.3) → more predictable and consistent.
High temperature (0.7–1.0+) → more creative and varied.

Easy example:

Temperature = 0.0
User: Say hello
AI: Hello!

Temperature = 1.0
User: Say hello
AI: Hey there! 👋 Great to see you!

The same question can get more varied answers with higher temperature.

B. max_output_tokens
This controls how long the AI's response can be.

For example:
max_output_tokens = 50
→ AI can generate up to roughly 50 tokens.

max_output_tokens = 500
→ AI can generate a much longer response.

Important: It is a maximum limit, not a requirement. Setting 500 doesn't mean the AI will always use 500 tokens.

---

## 6. Finish Reasons

Every API response returns a `finish_reason`:
1. **`FinishReason.STOP`**: Generated successfully and stopped naturally.
2. **`FinishReason.MAX_TOKENS`**: Generation was cut off mid-sentence because `max_output_tokens` was reached.
3. **`FinishReason.SAFETY`**: Output was blocked by safety filters.
