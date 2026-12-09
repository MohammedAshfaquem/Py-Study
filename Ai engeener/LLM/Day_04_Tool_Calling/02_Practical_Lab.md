# 🧪 DAY 4: Practical Lab — Tool Execution Loop & Multi-Tool Routing

---

## 🎯 Lab Objective

Build a script (`src/day4_tool_calling.py`) that demonstrates:
1. Defining 3 mock database tools (`get_booking_status`, `cancel_booking`, `get_movie_showtimes`).
2. Detecting `function_calls` requested by the LLM.
3. Executing the Python tool and passing the `role="tool"` result back to the LLM.
4. Generating the final user-facing response.

---

## 💻 Code Architecture (`src/day4_tool_calling.py`)

```python
def run_tool_calling_loop(user_query: str):
    config = types.GenerateContentConfig(
        tools=[get_booking_status, cancel_booking, get_movie_showtimes],
        temperature=0.0
    )
    
    response = gemini_client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=user_query,
        config=config
    )

    if response.function_calls:
        # 1. Extract tool call
        call = response.function_calls[0]
        # 2. Execute Python function
        result = TOOL_REGISTRY[call.name](**call.args)
        # 3. Pass result back to LLM
        # ...
```

---

## 🚀 How to Run

Execute in your terminal:
```powershell
python -m src.day4_tool_calling
```

---

## 📊 Expected Output Highlights

```text
==================================================
🚀 DAY 4: Tool & Function Calling Loop
==================================================

👤 User Query: "Can you check where booking BK-101 is?"
🤖 LLM requested tool execution!
  • Tool Requested: get_booking_status
  • Tool Arguments: {'booking_id': 'BK-101'}
⚙️ [PYTHON TOOL EXECUTED] get_booking_status(booking_id='BK-101')
🤖 Final Assistant Answer:
Your booking BK-101 is for the movie 'Inception' at seat A12, and its current status is CONFIRMED.

-----------------------------------------------------------------
👤 User Query: "Please cancel my ticket BK-102."
🤖 LLM requested tool execution!
  • Tool Requested: cancel_booking
  • Tool Arguments: {'booking_id': 'BK-102'}
⚙️ [PYTHON TOOL EXECUTED] cancel_booking(booking_id='BK-102')
🤖 Final Assistant Answer:
Booking BK-102 for 'Interstellar' has been successfully cancelled.
```
