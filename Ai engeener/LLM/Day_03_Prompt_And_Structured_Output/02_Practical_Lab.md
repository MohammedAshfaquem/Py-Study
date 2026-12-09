# 🧪 DAY 3: Practical Lab — Pydantic Validation & Data Extraction

---

## 🎯 Lab Objective

Build a script (`src/day3_structured_output.py`) that demonstrates:
1. Intent classification forced into a Pydantic schema (`SupportIntent`).
2. Unstructured customer email extraction into a structured ticket model (`TicketDetails`).
3. Graceful handling of missing/optional fields (`booking_id: Optional[str] = None`).

---

## 💻 Code Architecture (`src/day3_structured_output.py`)

```python
class SupportIntent(BaseModel):
    intent: str = Field(description="Categorized intent")
    booking_id: Optional[str] = Field(default=None)
    confidence: float
    urgency: str

config = types.GenerateContentConfig(
    system_instruction="You are an intent classifier for a movie support backend.",
    response_mime_type="application/json",
    response_schema=SupportIntent,
    temperature=0.0
)
```

---

## 🚀 How to Run

Execute in your terminal:
```powershell
python -m src.day3_structured_output
```

---

## 📊 Expected Output Highlights

```text
==================================================
🚀 DAY 3: Prompt Engineering & Structured Outputs
==================================================

--- Experiment 1: Classifying User Intent into Pydantic ---
Input Query: 'URGENT! My show starts in 10 mins. Can you tell me if booking BK-9941 is confirmed?'
Parsed Pydantic Object: intent='booking_status' booking_id='BK-9941' confidence=1.0 urgency='HIGH'
  • Intent:     booking_status
  • Booking ID: BK-9941
  • Confidence: 1.0
  • Urgency:    HIGH

-----------------------------------------------------------------
--- Experiment 2: Data Extraction from Unstructured Email ---
Extracted Pydantic Object:
  • Customer Name:  Sarah Jenkins
  • Movie Name:     Avatar 3
  • Ticket Count:   3
  • Preferred Time: 7:30 PM
  • Contact Phone:  555-0199

-----------------------------------------------------------------
--- Experiment 3: Handling Missing Fields Safely ---
Input Query: 'What movies are playing this weekend?'
Parsed Pydantic Object: intent='showtime_inquiry' booking_id=None confidence=1.0 urgency='LOW'
  • Intent:     showtime_inquiry
  • Booking ID: None (Safely defaulted to None!)
```
