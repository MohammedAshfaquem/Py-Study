# 🧠 Revision Quiz — Days 4 & 5 (Tool Calling, Streaming, Multimodal & Embeddings)

Test your knowledge before moving to Day 6 (Production LLM APIs).

---

## 🔴 Part 1: Day 4 — Tool / Function Calling (Q1 – Q10)

### Q1. Why is Tool / Function Calling required for LLM applications?
- A) Because LLMs cannot speak English.
- B) Because LLMs cannot directly access live databases, execute Python code, or trigger external APIs on their own.
- C) Because tool calling makes responses 100x cheaper.
- D) Because Python requires tools to compile.

### Q2. How does the LLM API discover what Python functions are available for tool calling?
- A) It scans your entire hard drive automatically.
- B) You pass Python functions into the `tools=[...]` array in `GenerateContentConfig`.
- C) You must write C++ plugins.
- D) Functions are passed as environment variables.

### Q3. How does the LLM API know WHEN to call a specific function and WHAT parameters to extract?
- A) The LLM inspects the function name, docstring description, and argument type hints.
- B) The LLM guesses randomly.
- C) The user must type the function name in SQL format.
- D) By reading the filename.

### Q4. In the 5-step Tool Calling loop, what does the LLM return when it decides a tool is needed?
- A) A final text string to the user.
- B) A `function_calls` proposal object containing the target function name and extracted arguments.
- C) An error message.
- D) A blank response.

### Q5. What is the role of `TOOL_REGISTRY` in a production tool-calling backend?
- A) It stores the API key.
- B) It acts as a safe dictionary mapping function names (`str`) to verified Python function objects for execution dispatching.
- C) It compresses prompt tokens.
- D) It formats HTML.

### Q6. After your Python script executes a requested tool function, how do you send the result back to the LLM?
- A) You append a Content object with `role="tool"` and `Part.from_function_response(...)`.
- B) You start a new chat session.
- C) You print the result in the console.
- D) You cannot send tool results back.

### Q7. What is the Golden Security Rule regarding LLM Tool Calling?
- A) Always execute any command the LLM asks for.
- B) Never blindly execute LLM tool arguments without validating parameters, types, and user authorization in your backend.
- C) Store tool passwords inside system prompts.
- D) Disable database permissions.

### Q8. If a user asks *"What movies are playing tonight?"*, which tool will the LLM select if you exposed `get_booking_status`, `cancel_booking`, and `get_movie_showtimes`?
- A) `cancel_booking`
- B) `get_movie_showtimes`
- C) `get_booking_status`
- D) It will call all 3 tools.

### Q9. What temperature setting is recommended when running tool-calling requests?
- A) 1.5 (High creative variation)
- B) 0.0 (Low deterministic selection)
- C) 0.9
- D) Temperature does not affect tool selection.

### Q10. What happens if the LLM requests a tool call, but your user query does not require any tool?
- A) The API crashes.
- B) The LLM bypasses tools and returns a direct natural language response in `response.text`.
- C) The database is deleted.
- D) It throws a 503 error.

---

## 🔵 Part 2: Day 5 — Streaming, Multimodal & Embeddings (Q11 – Q20)

### Q11. What is the primary user experience (UX) benefit of Real-Time Token Streaming?
- A) It reduces API pricing.
- B) It reduces perceived latency by displaying tokens on screen chunk-by-chunk within 200ms instead of waiting for the full response.
- C) It eliminates the need for an API key.
- D) It encrypts the response.

### Q12. Which Gemini SDK method is used for real-time response streaming?
- A) `client.models.generate_content()`
- B) `client.models.generate_content_stream()`
- C) `client.models.embed_content()`
- D) `client.models.list()`

### Q13. In Python streaming code, why do we use `for chunk in response_stream:`?
- A) Because `response_stream` is a live generator that yields text chunks over the network as they are generated.
- B) Because Python requires a loop for all print statements.
- C) To slow down the response.
- D) To count words.

### Q14. What does `flush=True` do in `print(chunk.text, end="", flush=True)`?
- A) It deletes the text after printing.
- B) It forces the terminal/operating system to display the text chunk immediately without buffering.
- C) It converts text to uppercase.
- D) It saves text to a file.

### Q15. What does "Multimodal" mean when referring to modern LLM APIs?
- A) The model can run on multiple operating systems.
- B) The model can process multiple media types (text, images, audio, documents) in a single request payload.
- C) The API supports multiple credit cards.
- D) The API can translate languages automatically.

### Q16. How do you pass an image screenshot to Gemini alongside a text prompt?
- A) Convert the image to audio.
- B) Pass both the PIL Image object (or byte payload) and text prompt in the `contents=[img, "Extract info"]` list.
- C) Image inputs are not supported by LLM APIs.
- D) Paste the image URL into a `.env` file.

### Q17. What is a Text Embedding?
- A) A compressed zip archive of text.
- B) A dense numerical vector (array of floats) that represents the semantic meaning of a piece of text.
- C) An HTML tag for embedding videos.
- D) A database index key.

### Q18. Which Gemini embedding model was used in our Day 5 project?
- A) `gemini-3.5-flash-lite`
- B) `gemini-embedding-001`
- C) `gpt-4o`
- D) `claude-3.5-sonnet`

### Q19. What does Cosine Similarity measure when comparing two text embedding vectors?
- A) The total character length of the text.
- B) The mathematical angle/distance between vector coordinates to determine how semantically related the two texts are.
- C) The loading time of the API call.
- D) The number of vowels in the sentence.

### Q20. If Cosine Similarity between Query A (*"Cancel ticket"*) and Query B (*"Get refund"*) is `0.6740`, and Query A vs Query C (*"Capital of France"*) is `0.4490`, what does this indicate?
- A) Query B is semantically much closer in meaning to Query A than Query C.
- B) Query C is identical to Query A.
- C) All queries mean the exact same thing.
- D) Cosine similarity calculation failed.
