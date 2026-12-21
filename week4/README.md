# Week 4 - Production GenAI & Deployment

Skill Nexis Generative AI & LLMs Internship, Week 4 work by Vinit Jadhav.

## Files
- `week4-assignment.md` - explanation of all 4 tasks
- `rag_core.py` - shared TF-IDF retrieval + grounded answers (Week 2 idea)
- `fastapi_rag_service.py` - RAG chatbot web service, streaming responses
- `hallucination_check.py` - answer cross-check against source documents
- `cost_monitor.py` - token-usage tracking and cost report
- `API_DOCS.md` - API documentation for the service
- `mini-project/student_assistant.py` - major project platform
- `mini-project/REPORT.md` - technical report of the major project

Demo mode note: no API key or GPU is used. Retrieval is TF-IDF
instead of embeddings, answers are extractive from sources, the
fine-tuned model part is the Week 3 LoRA config (real training
needs a GPU), and deployment is local (FastAPI-ready code, not
actually put on cloud). Everything is labelled honestly.

## How to run
```
python rag_core.py
python fastapi_rag_service.py --demo
python fastapi_rag_service.py --serve   # http://localhost:8000
python hallucination_check.py
python cost_monitor.py
python mini-project/student_assistant.py
```

With FastAPI installed: `uvicorn fastapi_rag_service:app --reload`
then open `http://localhost:8000/docs` for interactive API docs.
Without FastAPI, the same file runs a stdlib fallback server.
