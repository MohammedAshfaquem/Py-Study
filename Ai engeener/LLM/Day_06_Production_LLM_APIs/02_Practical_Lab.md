# 🧪 DAY 6: Practical Lab — Complete Production LLM Architecture

---

## 🎯 Lab Objective

Build a production wrapper (`src/day6_production_wrapper.py`) featuring:
1. Prompt injection defense (`sanitize_and_validate_prompt`).
2. Zero-Trust tool authorization check (`check_user_authorization`).
3. Resilient `ProductionLLMClient` with exponential backoff, jitter, 5s timeout, model fallback, and structured JSON observability logging.

---

## 💻 Code Architecture (`src/day6_production_wrapper.py`)

```python
class ProductionLLMClient:
    async def generate_with_resilience(self, contents, config=None, request_id=None):
        req_id = request_id or f"req_{uuid.uuid4().hex[:8]}"
        start_time = time.time()
        
        for attempt in range(1, self.max_retries + 1):
            try:
                response = await asyncio.wait_for(
                    loop.run_in_executor(None, lambda: gemini_client.models.generate_content(...)),
                    timeout=self.timeout_seconds
                )
                self._log_structured(req_id, "REQUEST_SUCCESS", {...})
                return response
            except asyncio.TimeoutError:
                if attempt == self.max_retries:
                    return await self._execute_fallback(req_id, contents, config)
```

---

## 🚀 How to Run

Execute in your terminal:
```powershell
python -m src.day6_production_wrapper
```

---

## 📊 Expected Output Highlights

```text
==================================================
🚀 DAY 6: Complete Production LLM Architecture
==================================================

--- 1. Security: Prompt Injection Filter ---
Output: 🚨 [SECURITY ALERT] Prompt injection detected: 'ignore all instructions'! Request blocked.

--- 2. Security: Zero-Trust Authorization Check ---
⛔ [AUTHORIZATION DENIED] User 'alex' is NOT authorized to access booking 'BK-102'!
Blocked unauthorized action before execution!

--- 3. Observability & Resilient Request Execution ---
2026-09-15 19:55:25 [INFO] {"request_id": "req_a8f12c", "event": "REQUEST_START", "model": "gemini-3.5-flash-lite"}
2026-09-15 19:55:26 [INFO] {"request_id": "req_a8f12c", "event": "REQUEST_SUCCESS", "model": "gemini-3.5-flash-lite", "attempt": 1, "latency_ms": 1120, "input_tokens": 12, "output_tokens": 42, "total_tokens": 54, "finish_reason": "FinishReason.STOP"}

🤖 Answer: Movie ticket cancellation refund policies depend on...
```
