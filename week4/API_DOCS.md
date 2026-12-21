# API Documentation - RAG Chatbot Service

By Vinit Jadhav, Skill Nexis Generative AI & LLMs Internship, Week 4.
Service file: `fastapi_rag_service.py`. Base URL (local): `http://localhost:8000`

## How to run

With FastAPI (recommended):

```
pip install fastapi uvicorn
uvicorn fastapi_rag_service:app --reload
```

Without any package (stdlib fallback, same endpoints):

```
python fastapi_rag_service.py --serve
```

FastAPI mode me automatic interactive docs bhi milte hain:
`http://localhost:8000/docs`

## Endpoints

### GET /health
Service zinda hai ya nahi check karne ke liye.

Response:
```json
{"status": "ok", "service": "rag-chatbot"}
```

### POST /ask
Question bhejo, grounded answer + sources + hallucination score milega.

Request:
```json
{"question": "What is RAG?"}
```

Response:
```json
{
  "question": "What is RAG?",
  "answer": "RAG means Retrieval Augmented Generation.",
  "sources": [{"id": "doc2", "title": "RAG Notes", "score": 0.1234}],
  "grounded": true,
  "hallucination_score": 1.0,
  "verdict": "grounded - answer matches sources",
  "usage": {"time": "14:30:00", "model": "demo-local",
            "input_tokens": 3, "output_tokens": 9, "cost_usd": 0.0}
}
```

Agar jawab notes me nahi hai to `grounded: false` aur answer
"Sorry, this is not available in my notes." aata hai - system
jhootha jawab nahi banata.

### GET /ask/stream?q=What+is+RAG
Wahi jawab streaming me: words chhote chunks me ek-ek karke
aate hain (Content-Type: text/plain), aakhir me sources ki line.
Real LLM apps me aise hi token-by-token streaming hoti hai.

### GET /usage
Cost monitor ka report: total requests, input/output tokens,
total estimated cost, aur har request ka log.

## Notes (honest demo)
- Retrieval TF-IDF hai (Week 2 style), embeddings/vector DB nahi.
- Answer extractive hai (source ka best sentence), LLM-generated
  nahi, kyunki API key use nahi ki. Real version me retrieved
  chunks LLM ko diye jayenge.
- Token count estimate hai (lagbhag 4 characters = 1 token).
