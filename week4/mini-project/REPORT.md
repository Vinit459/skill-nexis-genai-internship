# Technical Report - Student Notes Assistant

By Vinit Jadhav, Skill Nexis Generative AI & LLMs Internship, Week 4.

## Problem
Students ke notes bikhre hote hain aur revision ke time sahi
jawab dhundhna mushkil hota hai. Ek normal chatbot jhootha
jawab (hallucination) bhi de sakta hai. Isliye ek aisa assistant
chahiye jo sirf notes se jawab de, source bataye, aur apni
quality aur cost khud monitor kare.

## Architecture
```
Question
  -> TF-IDF retrieval over notes (rag_core.py)
  -> Grounded answer + sources
  -> Hallucination check (answer vs source words)
  -> Cost monitor (tokens + cost log)
  -> Response / dashboard
```
Web layer `fastapi_rag_service.py` hai: FastAPI app (agar
installed ho) warna stdlib fallback, streaming endpoint ke saath.

## Components
1. **RAG pipeline** - 5 domain documents (Python, RAG, LLM,
   Deployment, Exam Tips notes), TF-IDF index, top-2 retrieval,
   extractive answer. Notes me jawab na ho to system mana kar
   deta hai, jhooth nahi banata.
2. **Fine-tuned model** - Week 3 me LoRA config (rank 8, alpha
   16, GPT-2) aur Q&A dataset ready hai. Real training GPU
   mangti hai, isliye ye part honest demo hai, trained model
   claim nahi kiya gaya.
3. **Evaluation framework** - 5 test questions, har ek ke
   expected keywords. Demo run me saare pass hue (result
   `student_assistant.py` chalane par dikhta hai).
4. **Monitoring** - har request ka hallucination score, tokens
   aur cost log hota hai; `dashboard.html` me table + summary.
5. **Deployment** - code FastAPI service ke roop me ready hai
   (`uvicorn fastapi_rag_service:app`), streaming ke saath.
   Cloud par actually deploy nahi kiya gaya; local run hi
   live demo hai. Cloud par dalne ke liye Dockerfile + koi
   free hosting (Render/Railway) agla step hoga.

## Limitations (honest)
- TF-IDF embeddings jitna smart nahi hai; synonyms miss ho
  sakte hain. Real version: embeddings + ChromaDB/Pinecone.
- Answer extractive hai, LLM-generated nahi (API key nahi use
  ki). Real version: retrieved chunks LLM ko prompt me diye
  jayenge.
- Hallucination check word-overlap hai; real version me
  semantic similarity / NLI model better hoga.
- Token count estimate hai (4 characters = 1 token), prices
  example rates hain.

## What I learned
Production GenAI sirf model nahi hota - service banana,
streaming, jawab verify karna, cost track karna aur
documentation, ye sab milkar ek real product banta hai.
