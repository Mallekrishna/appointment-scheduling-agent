# Appointment Scheduling Agent — Demo

## Overview
This project is a demo backend for a chat-based medical appointment scheduling agent.  
It includes:
- A mock Calendly API (`/api/calendly/availability`, `/api/calendly/book`)
- A chat endpoint (`/chat`) implementing a multi-turn conversational booking flow
- A simple RAG-style FAQ retriever (embeddings or TF-IDF fallback)
- In-memory session state and simple tests


## Tech Stack

- Python 3.10+
- FastAPI
- Pydantic
- HTTPX
- Pytest
- In-memory Vector Store (RAG)
- Postman / Swagger for testing

---

## Project Structure

```

appointment-scheduling-agent/
├── backend/
│   ├── main.py
│   ├── api/
│   │   ├── chat.py
│   │   └── calendly_integration.py
│   ├── agent/
│   │   ├── scheduling_agent.py
│   │   └── prompts.py
│   ├── tools/
│   │   ├── availability_tool.py
│   │   └── booking_tool.py
│   ├── rag/
│   │   ├── embeddings.py
│   │   ├── vector_store.py
│   │   └── faq_rag.py
│   └── models/
│       └── schemas.py
├── data/
│   └── clinic_info.json
├── tests/
│   └── test_agent.py
├── README.md
└── architecture_diagram.png

```

---

## How to Run the Project

### 1. Create Virtual Environment
```

python -m venv venv
venv\Scripts\activate

```

### 2. Install Dependencies
```

pip install -r requirements.txt

```

### 3. Start the Server
```

uvicorn backend.main:app --reload

```

Server will run at:
```

[http://127.0.0.1:8000](http://127.0.0.1:8000)

```

---

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET    | /health  | Health check |
| POST   | /api/chat | Main chat endpoint |
| POST   | /api/calendly/availability | Get available slots |
| POST   | /api/calendly/book | Book appointment |

---

## Chat API Example (Postman)

### Request
```

POST /api/chat

````

```json
{
  "conversation_id": "conv1",
  "user_message": "I want to book an appointment"
}
````

### Response

```json
{
  "conversation_id": "conv1",
  "reply_text": "What is the main reason for your visit?",
  "booked": false
}
```

---

## Conversational Flow

1. User starts booking
2. System asks for visit reason
3. System asks for date and time
4. Available slots are suggested
5. User selects a slot
6. User provides patient details
7. Appointment is booked and confirmed

---

## FAQ (RAG) Support

Clinic information is stored in:

```
data/clinic_info.json
```

FAQ search uses:

* Dummy embeddings
* In-memory vector database
* Similarity-based retrieval

Example:

```
User: What insurance do you accept?
System: Insurance: We accept Aetna, BlueCross, and UnitedHealthcare.
```

---

## Edge Case Handling

* Invalid date format
* No available slots
* Incorrect patient details format
* API failure fallback message
* FAQ during booking with context switch

---

## Running Tests

```
pytest -q
```

Tests cover:

* Successful booking flow
* FAQ handling

---

## Architecture

Refer to the file:

```
architecture_diagram.png
```

---

## Author

Senior Python Backend Engineer – Technical Assignment

```

---

✅ Ippudu README file complete ✅

---

# ✅ PART 2: Architecture Diagram – Step by Step

Interview/assessment lo **diagram compulsory impression factor**.  
Simple ga draw chesina chaalu.

---

## 🔹 Option 1: Super Easy Way (Recommended)

### Step 1: Open this site in browser:
👉 https://app.diagrams.net  

### Step 2: Click:
- **Blank Diagram**
- Choose **Device**

---

### Step 3: Draw these boxes:

Draw **6 boxes** and connect with arrows:

```

[ User / Postman ]
↓
[ FastAPI /api/chat ]
↓
[ Scheduling Agent ]
↓
-

| Availability Tool     |
| Booking Tool          |
| FAQ RAG Tool          |
-------------------------

↓          ↓          ↓
[Mock API] [Mock API] [Vector DB]
↓                     ↓
[doctor_schedule]   [clinic_info.json]

```

---

### Step 4: Save the file

- File → Export As → PNG
- Name:  
```

architecture_diagram.png

```
- Save it inside:
```

appointment-scheduling-agent/

```

✅ Done – diagram complete.

---

## 🔹 Option 2: Ultra Simple Shortcut (If drawing tools confusing)

Open **PowerPoint / Paint / Word** and draw 5 simple boxes with arrows:

```

User → /api/chat → Agent → Tools → APIs + RAG

```

Screenshot save as:
```

architecture_diagram.png

```

---

# ✅ Final Folder Check (Before Submission)

Your root folder should look like this:

```

appointment-scheduling-agent/
├── backend/
├── data/
├── tests/
├── README.md ✅
└── architecture_diagram.png ✅

```

---

# ✅ Summary – You Are Now Submission Ready 🎯

✅ Backend working  
✅ Postman tested  
✅ FAQ RAG included  
✅ Edge cases covered  
✅ README added  
✅ Architecture diagram added  

---

👉 **Next Step (Optional but Powerful):**  
If you want, you can send me:

- Screenshot of your folder structure  
- Screenshot of Swagger `/docs`  
- Or paste your `README.md`

I’ll do a **final review like a real interviewer** and tell you exactly what to improve before submission. 💼🚀
```
