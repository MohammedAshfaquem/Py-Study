# 🧠 Revision Quiz — Days 1, 2 & 3 (LLM API Mastery)

Test your knowledge before moving to Day 4 (Tool & Function Calling).

---

## 🟢 Part 1: Day 1 — LLM API Fundamentals (Q1 – Q10)

### Q1. What is an LLM API at its fundamental level?
- A) A database query engine that returns SQL rows.
- B) A stateless predictive function that receives tokens, processes context, and predicts/generates next tokens.
- C) A stateful WebSocket server that remembers all past sessions automatically.
- D) A local machine learning compiler.

### Q2. Which statement correctly distinguishes a Provider from a Model?
- A) Provider is the model weight, and Model is the API key.
- B) Provider is the cloud organization (e.g. Google), while Model is the specific AI version (e.g. `gemini-3.5-flash-lite`).
- C) Provider is Python, and Model is FastAPI.
- D) They are identical terms.

### Q3. Why should API keys NEVER be committed to Git repositories?
- A) Because Git will compress the API key and corrupt it.
- B) Because public repositories can be scanned by bot attackers who will steal your key and incur massive billing costs.
- C) Because Python `.env` files only work on Windows.
- D) Because Gemini API keys change every 5 minutes.

### Q4. Which role in an LLM API payload is used to set overall persona, guardrails, and behavioral rules?
- A) `user`
- B) `assistant` / `model`
- C) `system`
- D) `tool`

### Q5. What is the approximate conversion rule of thumb for English tokens?
- A) 1 token = 10 words
- B) 1 token ≈ 4 characters or ~0.75 words
- C) 1 token = 1 complete sentence
- D) 1 token = 1 kilobyte

### Q6. If your request sends 400 prompt tokens and receives 100 response tokens, what is your total token usage?
- A) 400 tokens
- B) 100 tokens
- C) 500 tokens
- D) 300 tokens

### Q7. When should you use a low Temperature setting (e.g. 0.0)?
- A) When writing creative poetry and storytelling.
- B) When performing deterministic tasks like JSON parsing, intent classification, and coding.
- C) When you want the LLM to invent random facts.
- D) Temperature 0.0 disables the model completely.

### Q8. What does a `finish_reason` of `MAX_TOKENS` mean?
- A) The model completed its answer naturally and stopped.
- B) The generation was stopped because it hit the `max_output_tokens` limit mid-sentence.
- C) The request failed due to an invalid API key.
- D) The output was blocked by safety filters.

### Q9. What is a Model Context Window?
- A) The desktop window size of your IDE.
- B) The maximum total number of tokens (Input + Output) a model can process in a single request.
- C) The speed of your internet connection.
- D) The number of CPU cores on the server.

### Q10. What does `top_p` control in generation parameters?
- A) The price per token.
- B) Nucleus probability sampling that cuts off the long tail of low-probability candidate words.
- C) The timeout in seconds.
- D) The maximum number of retries.

---

## 🟡 Part 2: Day 2 — Conversations, Chat & Memory (Q11 – Q20)

### Q11. Are standard LLM API endpoints (`generate_content`) inherently stateful on the cloud server?
- A) Yes, the server automatically stores all chat history in a database for you.
- B) No, they are 100% stateless; your backend application must resend message history on every turn.
- C) Yes, but only if you use Windows OS.
- D) No, LLMs can only process 1 message per day.

### Q12. In a stateful chat payload, what role is assigned to previous AI responses?
- A) `system`
- B) `user`
- C) `model` / `assistant`
- D) `admin`

### Q13. Why does unmanaged conversation history become problematic in production?
- A) History turns degrade image quality.
- B) Token counts grow exponentially, increasing API cost, latency, and risking context window overflow.
- C) Python lists cannot store more than 5 items.
- D) The API key expires when history reaches 3 turns.

### Q14. What is the "Sliding Window" memory strategy?
- A) Retaining only the last $N$ turns of messages and dropping older ones.
- B) Resizing the browser window during chat.
- C) Retaining all messages forever.
- D) Deleting user messages and keeping only system prompts.

### Q15. What is the primary advantage of the "Conversation Summarization" strategy?
- A) It eliminates the need for an API key.
- B) It condenses old turns into a brief summary block, preserving key facts while keeping active token counts low.
- C) It guarantees 0ms latency.
- D) It bypasses all safety filters.

### Q16. How should message roles alternate in a valid multi-turn payload?
- A) `user` → `user` → `user`
- B) Alternating between `user` and `model` (with system instructions provided in config).
- C) `model` → `model` → `user`
- D) Roles do not matter in API requests.

### Q17. Why is managing conversation history in a Python list better for FastAPI than relying on in-memory SDK chat objects?
- A) In-memory SDK objects cannot handle text.
- B) A Python list can be easily saved to/restored from a database (PostgreSQL/Redis) across multi-worker FastAPI servers.
- C) In-memory SDK objects cost double the price.
- D) FastAPI doesn't support Python objects.

### Q18. In our Day 2 practical project, what triggered the summarization function?
- A) When the user typed "exit".
- B) When the conversation history reached 10 messages (5 turns).
- C) When the temperature dropped to 0.0.
- D) When a 503 error occurred.

### Q19. After summarization occurs, what does the active context payload contain?
- A) Only the current user message.
- B) The generated summary + recent active turns + current user message.
- C) Raw history of all past 50 messages.
- D) An empty array.

### Q20. What happens if message history exceeds the model's context window limit?
- A) The API automatically upgrades your account.
- B) The API request fails with a context length exceeded error (or truncates input).
- C) The API returns random numbers.
- D) Nothing changes.

---

## 🟠 Part 3: Day 3 — Prompt Engineering & Structured Outputs (Q21 – Q30)

### Q21. Why is free-form unstructured text (`"Sure, your ticket BK12 is confirmed!"`) hard to use in a backend service?
- A) It is too fast to process.
- B) It requires fragile regex/parsing that breaks whenever the LLM changes phrasing.
- C) Python cannot read text strings.
- D) Unstructured text costs 10x more tokens.

### Q22. What are the 5 core blocks of a production System Prompt?
- A) Header, Body, Footer, Script, Style.
- B) Role, Context, Constraints, Task, Output Format.
- C) Import, Function, Class, Return, Main.
- D) User, Pass, Host, Port, Database.

### Q23. What is "Few-Shot Prompting"?
- A) Sending 0 examples to the model.
- B) Providing 1-3 concrete input/output example pairs in the prompt to guide edge-case behavior.
- C) Calling the API 100 times in a loop.
- D) Training a model from scratch.

### Q24. In the Google GenAI SDK, which config parameter forces the output to be JSON matching a Pydantic model?
- A) `response_mime_type="application/json"` and `response_schema=YourPydanticModel`
- B) `temperature=2.0`
- C) `max_output_tokens=1`
- D) `system_instruction="return text"`

### Q25. What Pydantic method parses a raw JSON string directly into a typed Python model instance?
- A) `YourModel.parse_text()`
- B) `YourModel.model_validate_json(response.text)`
- C) `json.dumps()`
- D) `str(response.text)`

### Q26. In Pydantic field definitions, why is the `description="..."` parameter important when passing schemas to LLMs?
- A) It is ignored by the LLM.
- B) The LLM reads the description string to understand what specific value to extract or compute for that field.
- C) It is required for Python syntax.
- D) It changes the model's temperature.

### Q27. How should optional fields (e.g. `booking_id` which might not be mentioned) be defined in Pydantic?
- A) `booking_id: str` (mandatory)
- B) `booking_id: Optional[str] = Field(default=None)`
- C) `booking_id: int = 0`
- D) `booking_id: list = []`

### Q28. What happens if the LLM output fails Pydantic validation?
- A) Pydantic raises a `ValidationError` allowing your backend to handle or retry gracefully.
- B) Your computer shuts down.
- C) The LLM API key is deleted.
- D) Pydantic ignores the error and inserts dummy data.

### Q29. What temperature setting is recommended when extracting structured JSON via Pydantic?
- A) 1.5 (High randomness)
- B) 0.0 (Deterministic & factual)
- C) 0.9 (Creative)
- D) Temperature does not affect JSON.

### Q30. What is the modern trending pattern for FastAPI + LLM integration?
- A) Manual string splitting on free-form LLM text.
- B) Defining Pydantic schemas for input validation, passing them to LLM `response_schema`, and validating output with `model_validate_json()`.
- C) Storing LLM responses in plain text files without schema validation.
- D) Hardcoding responses in Python dicts.
