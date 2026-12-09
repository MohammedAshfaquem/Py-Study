# 🟡 DAY 2: Conversations, Chat & Memory — Study Notes

---

## 1. Stateless vs. Stateful Chat

* **Stateless API Call (`generate_content`)**: The API forgets everything after each request. It does not maintain a server-side session.
* **Stateful Chat Pattern**: The backend maintains the message history array `[User, Assistant, User, Assistant]` and passes it in the `contents` list on every request.

```text
Turn 1: Backend sends: [User: "Hi, I'm Alex"]
Turn 2: Backend sends: [User: "Hi, I'm Alex", Model: "Hi Alex!", User: "What's my name?"]
```

---

## 2. Context Window & Token Bloat

As conversation turns grow:
* Turn 1: 50 tokens
* Turn 10: 800 tokens
* Turn 30: 3,000 tokens

Sending unmanaged full history leads to high latency, expensive API bills, and eventual context limit errors.

---

## 3. Memory Management Strategies

| Strategy | How it works | Best for |
| :--- | :--- | :--- |
| **Sliding Window** | Keep only the last $N$ messages (e.g., last 6 messages). Drop older ones. | Quick simple chats. |
| **Summarization** | When history hits 10 messages, call LLM to condense older turns into 2-3 key bullet points. | Customer support bots where facts (Booking ID, Name) must be remembered. |
| **Hybrid** | Summary of past turns + last 2 recent turns. | Production Chat Apps. |

---

## 4. Message Role Hierarchy in Chat

In a multi-turn payload, roles must alternate cleanly:
```text
System Instruction ──► Sets bot rules & active summary
Content 1          ──► role: "user"
Content 2          ──► role: "model"
Content 3          ──► role: "user"
```
