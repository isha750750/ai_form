# React + Vite

This template provides a minimal setup to get React working in Vite with HMR and some ESLint rules.

Currently, two official plugins are available:

- [@vitejs/plugin-react](https://github.com/vitejs/vite-plugin-react/blob/main/packages/plugin-react) uses [Babel](https://babeljs.io/) (or [oxc](https://oxc.rs) when used in [rolldown-vite](https://vite.dev/guide/rolldown)) for Fast Refresh
- [@vitejs/plugin-react-swc](https://github.com/vitejs/vite-plugin-react/blob/main/packages/plugin-react-swc) uses [SWC](https://swc.rs/) for Fast Refresh

## React Compiler

The React Compiler is not enabled on this template because of its impact on dev & build performances. To add it, see [this documentation](https://react.dev/learn/react-compiler/installation).

## Expanding the ESLint configuration

If you are developing a production application, we recommend using TypeScript with type-aware lint rules enabled. Check out the [TS template](https://github.com/vitejs/vite/tree/main/packages/create-vite/template-react-ts) for information on how to integrate TypeScript and [`typescript-eslint`](https://typescript-eslint.io) in your project.

#  AI CRM for HCP – Assignment Submission

##  Project Overview

This project is an **AI-powered CRM Interaction Module for Healthcare Professionals (HCPs)**. The system allows a user to paste or type **free-form interaction text** (meeting notes, conversations, calls, discussions, etc.), and the AI automatically **extracts structured CRM data** such as:

* Names of people involved (Dr, Mr, Ms, any name)
* Date and Time (explicitly mentioned in text)
* Summary of interaction
* Materials shared (PDF, demo, video, oral, audio, documents, etc.)
* Important topics discussed (pricing, dosage, side effects, follow-ups, etc.)
* Material source (oral, written, video, mixed)

The goal is to **reduce manual CRM data entry** and demonstrate how **AI + LangGraph-style orchestration** can be used in real enterprise workflows.

---

##  Architecture

### High-Level Flow

```
User Text Input (Frontend)
        ↓
React UI (Form + AI Panel)
        ↓
FastAPI Backend (/analyze)
        ↓
NLP + AI Processing (spaCy / Rules / LLM-ready)
        ↓
Structured JSON Output
        ↓
Auto-filled CRM Form (Frontend)
```

---

## Tech Stack

### Frontend

* React + Vite
* Redux Toolkit
* Axios
* Modern Card-based UI
* Loader & animated feedback

### Backend

* Python 3.11
* FastAPI
* spaCy (NER & linguistic processing)
* Uvicorn
* Pydantic

---

## 📁 Project Structure

```
ai-crm-hcp/
│
├── backend/
│   ├── app/
│   │   ├── main.py              # FastAPI entry point
│   │   ├── nlp_utils.py          # NLP extraction logic
│   │   └── schemas.py            # Pydantic schemas
│   ├── requirements.txt
│   └── venv/
│
├── frontend/
│   ├── src/
│   │   ├── app/
│   │   │   ├── features/
│   │   │   │   └── formSlice.js  # Redux state
│   │   │   ├── components/
│   │   │   │   ├── InteractionForm.jsx
│   │   │   │   ├── AIInteraction.jsx
│   │   │   │   └── Loader.jsx
│   │   ├── App.jsx
│   │   └── main.jsx
│   └── index.html
│
└── README.md
```

---

### Backend Setup Instructions

###  Navigate to backend

```bash
cd backend
```

###  Create & activate virtual environment

```bash
py -3.11 -m venv venv
venv\Scripts\activate
```

###  Install dependencies

```bash
pip install -r requirements.txt
python -m spacy download en_core_web_sm
```

###  Run backend server

```bash
uvicorn app.main:app --reload
```

Backend will run at:

```
http://127.0.0.1:8000
```

Swagger UI:

```
http://127.0.0.1:8000/docs
```

---

##  Frontend Setup Instructions

###  Navigate to frontend

```bash
cd frontend
```

###  Install dependencies

```bash
npm install
```

###  Run development server

```bash
npm run dev
```

Frontend runs at:

```
http://localhost:5173
```

---

##  Example Input

```text
Yesterday I met Dr Rahul and Mr Suresh at 6:30 pm.
We discussed pricing, dosage and side effects.
I shared a pdf, demo video and explained orally.
Follow up next week.
```

##  Example Output

```json
{
  "names": ["Dr Rahul", "Mr Suresh"],
  "date": "Yesterday",
  "time": "6:30 PM",
  "summary": "Discussion on pricing, dosage and side effects with follow-up planned.",
  "materials": ["PDF", "Video", "Oral"],
  "importantTopics": ["Pricing", "Dosage", "Side Effects", "Follow Up"],
  "materialSource": ["Written", "Video", "Oral"]
}
```

---

##  AI Design Philosophy

* No hard dependency on prefixes like `Dr` or `Mr`
* Works with **any natural language input**
* Extracts only what is **explicitly present in text**
* Ready to be extended with:

  * LangGraph
  * LLM-based entity reasoning
  * Vector memory
  * Conversation history

---

##  Assignment Objectives Covered

✔ AI-based CRM interaction parsing
✔ Structured data extraction from unstructured text
✔ Clean frontend + backend separation
✔ Modern UI experience
✔ Real-world enterprise use case (HCP CRM)

---

## Future Enhancements

* LangGraph agent orchestration
* Multi-interaction timeline
* Editable AI suggestions
* Voice-to-text input
* Database persistence

---

##  Final Notes

This project demonstrates how **AI can directly power enterprise CRM workflows**, eliminating manual data entry and improving data quality.

Thank you for reviewing this submission.
<img width="1245" height="584" alt="image" src="https://github.com/user-attachments/assets/8b5c12a2-9e68-459f-9e07-07841a4686f8" />

