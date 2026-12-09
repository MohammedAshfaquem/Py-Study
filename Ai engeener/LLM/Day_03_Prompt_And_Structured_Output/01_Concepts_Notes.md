# 🟠 DAY 3: Prompt Engineering & Structured Outputs — Study Notes

---

## 1. Why Structured Outputs Matter for Backend Engineering

In traditional web applications, APIs return JSON so that downstream services, databases, and frontends can consume typed properties safely.

* **Unstructured Output** (`text`): *"Sure, your booking MOV-123 is confirmed."*  
  ❌ Problem: Difficult to parse reliably with regex. Fragile if wording changes.
* **Structured Output** (`JSON + Pydantic`):  
  ```json
  {
    "intent": "booking_status",
    "booking_id": "MOV-123",
    "confidence": 0.99
  }
  ```
  ✅ Benefit: Converts directly into a Pydantic object! Type-checked, validated, and ready for business logic.

---

## 2. Anatomy of a Production System Prompt

A well-engineered system prompt contains 5 blocks:

1. **Role**: Defines identity (`"You are an intent classification backend engine."`)
2. **Context**: Background knowledge about the domain (`"This API processes movie tickets."`)
3. **Constraints**: Mandatory guardrails (`"Never invent IDs. Use null if not found."`)
4. **Task**: Specific operation to perform (`"Extract booking details from prompt."`)
5. **Output Format**: Enforced JSON schema specification.

---

## 3. Zero-Shot vs. Few-Shot Prompting

* **Zero-Shot**: Providing instructions without example pairs.
* **Few-Shot**: Including 1-3 concrete input/output examples inside the system prompt:
  ```text
  Example 1:
  User: "Cancel my ticket BK-11"
  Output: {"intent": "cancel_ticket", "booking_id": "BK-11"}
  ```

---

## 4. Gemini SDK Native Pydantic Enforcement

Instead of manually crafting JSON schema strings, pass your Pydantic class directly to `response_schema`:

```python
from pydantic import BaseModel, Field

class SupportIntent(BaseModel):
    intent: str = Field(description="One of: booking_status, cancel_ticket, general_faq")
    booking_id: Optional[str] = Field(default=None)

config = types.GenerateContentConfig(
    response_mime_type="application/json",
    response_schema=SupportIntent,
    temperature=0.0  # Factual determinism
)

response = gemini_client.models.generate_content(...)
intent_obj = SupportIntent.model_validate_json(response.text)
```
