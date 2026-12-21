# Major Project - Student Notes Assistant

Skill Nexis Generative AI & LLMs Internship, Week 4 major project
by Vinit Jadhav.

Domain-specific AI assistant for student notes, combining:
- RAG pipeline (`../rag_core.py`, TF-IDF retrieval, grounded answers)
- Hallucination check on every answer (`../hallucination_check.py`)
- Cost monitoring per request (`../cost_monitor.py`)
- Evaluation framework (5 test questions with expected keywords)
- Monitoring dashboard (generates `dashboard.html`)

## How to run
```
python student_assistant.py
```
Ye demo questions, evaluation result, cost report print karta hai
aur `dashboard.html` bana deta hai jise browser me khol sakte ho.

Web service version ke liye `../fastapi_rag_service.py` dekho.
Technical report: `REPORT.md`.

Honest demo notes: fine-tuned model Week 3 ki LoRA config hai
(real training GPU mangti hai), cloud deployment nahi kiya gaya
(code FastAPI-ready hai, local run hi live demo hai), aur LLM ki
jagah extractive grounded answers hain kyunki API key use nahi ki.
