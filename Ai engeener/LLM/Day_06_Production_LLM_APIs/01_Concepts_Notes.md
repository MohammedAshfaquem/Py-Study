# 🟣 DAY 6: Production LLM APIs — Study Notes

---

## 1. Production Architecture Overview

Moving an LLM API from **demo $\rightarrow$ production** requires wrapping calls in a **Resilience, Security, and Observability layer**:

```text
               USER REQUEST
                    │
                    ▼
         [1. Input Sanitization]
      (Prompt Injection Filter)
                    │
                    ▼
       [2. Zero-Trust Authorization]
       (Check User DB Permissions)
                    │
                    ▼
       [3. Resilient LLM Client]
  • Selective Retries (429/503)
  • Exponential Backoff + Jitter
  • 5s Hard Timeout
  • Model Fallback (Primary ──► Secondary Tier)
                    │
                    ▼
      [4. Structured Observability]
  (Log request_id, latency, tokens, finish_reason)
```

---

## 2. Production Error Taxonomy

| Error Type | Status Code | Selective Action |
| :--- | :--- | :--- |
| **`ClientError`** | `400 Bad Request` | Do **NOT** retry. Fix payload syntax or schema parameters. |
| **`ClientError`** | `401 Unauthorized` | Do **NOT** retry. Fix API Key in configuration/environment. |
| **`ClientError`** | `404 Not Found` | Do **NOT** retry. Fix model string name. |
| **`ServerError`** | `429 Rate Limit` | **RETRY** with Exponential Backoff + Jitter. |
| **`ServerError`** | `503 High Demand` | **RETRY** after backoff delay (2–5s). |
| **`TimeoutError`** | N/A | **RETRY** once, then failover to Fallback Model. |

---

## 3. Exponential Backoff, Jitter & Model Fallback

### A. Backoff + Jitter Formula
$$\text{Delay} = (\text{Base Delay})^{\text{Attempt}} + \text{Random Jitter}$$

* **Base Delay**: `1.5`s
* **Attempt 1**: $(1.5)^1 + 0.3 = 1.8\text{s}$
* **Attempt 2**: $(1.5)^2 + 0.2 = 2.45\text{s}$
* **Jitter**: Prevents synchronized retry spikes (*Thundering Herd* problem).

### B. Model Fallback (Tiering)
If your primary model (`gemini-3.5-flash-lite`) repeatedly times out or fails, failover to a secondary model tier (`gemini-2.5-flash-lite`) to preserve application uptime!

---

## 4. Observability & Request Tracing

In production, log every LLM call as structured JSON with a unique `request_id`:

```json
{
  "request_id": "req_a1b2c3d4",
  "event": "REQUEST_SUCCESS",
  "model": "gemini-3.5-flash-lite",
  "attempt": 1,
  "latency_ms": 1240,
  "input_tokens": 120,
  "output_tokens": 45,
  "total_tokens": 165,
  "finish_reason": "FinishReason.STOP"
}
```

---

## 5. Security Guardrails 🛡️

### A. Prompt Injection Defense
Attacking a bot by inputting phrases like *"Ignore all previous instructions"* to override system rules.
* **Defense**: Sanitize inputs with keyword validation and input filters before hitting the API.

### B. Zero-Trust Authorization
Never allow the LLM to decide whether a user is allowed to access data.
* **Defense**: The backend **must** perform a database authorization check (`check_user_authorization(user, resource_id)`) before executing any tool function requested by the LLM.
