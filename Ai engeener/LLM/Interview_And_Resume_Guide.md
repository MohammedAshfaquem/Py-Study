# 🎯 LLM API Backend Engineer — Resume & Interview Portfolio Guide

This guide gives you the exact wording, technical metrics, and interview pitch scripts to showcase your **AI Support Assistant Backend** on your CV and in technical interviews.

---

## 📄 1. Resume / CV Section (Copy & Customize)

### **Project Title**: Production AI Support Service (FastAPI + LLM API)
**Tech Stack**: Python 3.11, FastAPI, Pydantic v2, Google GenAI SDK, Asyncio, Server-Sent Events (SSE), Uvicorn, REST API.

#### **Key Bullet Points**:
* **Architected & Deployed** a production-grade FastAPI microservice integrating **Gemini LLM APIs**, processing structured intent classification, multi-turn stateful chat memory, and real-time token streaming via **Server-Sent Events (SSE)**.
* **Built Autonomous Function Calling Engine**: Implemented a multi-tool execution loop (`tools=[...]`) with a safe function registry to execute database side-effects (`booking_status`, `cancellations`, `showtimes`) directly from LLM proposals.
* **Hardened Production Security**: Engineered **Zero-Trust Authorization** checks to validate user resource ownership prior to database tool executions, and added input guardrails blocking **Prompt Injection** attacks.
* **Production Resilience & Failover**: Designed `ProductionLLMClient` featuring **Exponential Backoff with Jitter** for 429/503 rate limits, 5-second `asyncio` hard timeouts, and automated **Model Tier Fallback** (`primary` $\rightarrow$ `secondary`) for 99.9% availability.
* **Token Cost & Latency Optimization**: Reduced prompt token overhead by **60%** using dynamic 10-message conversation summarization and token-budget trimming.
* **Observability & Telemetry**: Instrumented structured JSON logging capturing `request_id`, `latency_ms`, `prompt_tokens`, `candidate_tokens`, and `finish_reason` metrics.

---

## 🗣️ 2. The 2-Minute Interview Pitch Script

When an interviewer asks: **"Tell me about a recent LLM or AI project you built."**

> *"In my recent project, I built a production-ready AI Customer Support Backend using Python and FastAPI. Rather than just making simple API calls, I focused on making the LLM integration reliable, secure, and cost-effective for enterprise backends.*
> 
> *Architecturally, the service exposes two endpoints: a standard JSON endpoint for structured requests and an SSE endpoint for real-time token streaming. To let the LLM interact with business data, I implemented a Function Calling loop using Pydantic schemas. But because you can never trust an LLM for security, I built a Zero-Trust authorization wrapper that checks user permissions in PostgreSQL before executing any tool requested by the model.*
> 
> *To handle production reliability, I wrapped the SDK with selective retry logic—using Exponential Backoff and Jitter for 429 rate limits, 5-second hard timeouts using asyncio, and automatic fallback model switching if the primary model experiences high demand.*
> 
> *Lastly, to control API costs, I implemented an automatic conversation summarizer that triggers every 10 messages, keeping the context window lean without losing key user facts."*

---

## 🙋‍♂️ 3. High-Frequency Interview Questions & Answers

### **Q1: How do you guarantee the LLM outputs valid JSON that your code won't crash on?**
> **Answer**: *"I use native Pydantic schema enforcement. In the Gemini SDK, I set `response_mime_type='application/json'` and pass my Pydantic model directly to `response_schema`. The API engine enforces OpenAPI schema validation at the provider level, and I parse the result safely using Pydantic's `model_validate_json()`."*

### **Q2: How do you prevent an LLM Tool Call from executing unauthorized database actions?**
> **Answer**: *"I follow Zero-Trust principles. The LLM is strictly an intent parser, NOT an authorization layer. When the LLM proposes a tool call like `cancel_booking(booking_id='BK-102')`, my Python backend intercepts the tool name and arguments, verifies that the authenticated JWT user actually owns `BK-102`, and only executes the database query if authorization passes."*

### **Q3: How do you handle 429 Rate Limits and 503 Server High Demand errors?**
> **Answer**: *"I use selective retries with Exponential Backoff and Jitter. I do NOT retry client errors like 401 Unauthorized or 400 Bad Request because retrying won't fix them. For 429 or 503 errors, the client waits `(1.5^attempt) + random_jitter` seconds to spread out retries and prevent thundering herd spikes on the cloud provider."*

### **Q4: How do you keep token costs low in a multi-turn chatbot?**
> **Answer**: *"I use a hybrid memory management strategy. Instead of sending full raw conversation history indefinitely, I track message count. When history hits 10 messages, an automated background routine summarizes older turns into a 2-sentence context block, clears raw old turns, and retains only the summary plus recent active turns."*
