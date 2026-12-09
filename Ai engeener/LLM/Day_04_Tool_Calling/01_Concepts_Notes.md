# 🔴 DAY 4: Tool & Function Calling — Study Notes

---

## 1. Why Tool Calling is Essential
Large Language Models do not have direct access to live databases, web APIs, or file systems. Without tools, LLMs can only generate text based on their pre-trained parameters.

**Tool Calling (Function Calling)** empowers the model to instruct your backend to execute specific Python code dynamically based on user intent.

---

## 2. The Complete 5-Step Tool Calling Loop

```text
Step 1: User asks query ──► LLM evaluates intent
Step 2: LLM detects tool need ──► Returns `function_calls` proposal payload (No text response)
Step 3: Backend inspects proposal ──► Executes target Python function safely
Step 4: Backend packs tool result ──► Appends `role="tool"` response payload
Step 5: LLM receives tool output ──► Generates final natural language answer
```

---

## 3. Exposing Tools in the Gemini SDK

To expose Python functions to Gemini, pass them in `tools` within `GenerateContentConfig`:

```python
def get_booking_status(booking_id: str) -> str:
    """Looks up booking status by ID.
    
    Args:
        booking_id: The booking reference code (e.g. BK-101).
    """
    return "Status: CONFIRMED"

config = types.GenerateContentConfig(
    system_instruction="Use tools when needed to answer user questions.",
    tools=[get_booking_status],  # Pass Python functions directly!
    temperature=0.0
)
```

> 💡 **Docstring & Type Hints**: The LLM reads the function docstring and argument type hints to determine **when** and **how** to call the function! Always write clear docstrings.

---

## 4. Security & Safety Principles ⭐⭐⭐⭐⭐

1. **Never Trust LLM Arguments Blindly**: Validate types and sanitize strings before running SQL queries or shell scripts.
2. **Authorization Enforcement**: Verify the authenticated user owns the `booking_id` before executing `cancel_booking()`.
3. **Use a Function Registry**: Map tool names to verified Python functions explicitly:
   ```python
   TOOL_REGISTRY = {
       "get_booking_status": get_booking_status,
       "cancel_booking": cancel_booking
   }
   ```
