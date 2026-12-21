# Week 4 Assignment - Production GenAI & Deployment

By Vinit Jadhav, Skill Nexis Generative AI & LLMs Internship.

## 1. RAG chatbot as a web service (FastAPI + streaming)
`fastapi_rag_service.py` Week 2 ke RAG ko ek web service banata
hai. Endpoints: `/health`, `POST /ask` (answer + sources),
`GET /ask/stream` (jawab word-by-word chunks me stream hota hai,
jaise ChatGPT me dikhta hai), aur `/usage`. Agar FastAPI
installed hai to real FastAPI app chalta hai aur `/docs` par
automatic API documentation milti hai. Agar package nahi hai to
stdlib `http.server` fallback wahi endpoints deta hai, taaki
demo har laptop par chale. Retrieval `rag_core.py` me TF-IDF hai
(Week 2 wala idea), answer source se grounded hai.

## 2. Hallucination detection
`hallucination_check.py` LLM ke jawab ko source documents se
cross-check karta hai. Jawab ke important words sources me
milte hain to score high (grounded), nahi milte to score low
aur verdict "likely hallucination". Test me grounded answer ko
high score mila aur banaya hua jhootha answer (NASA wala) low
score par pakda gaya. Real production me semantic/NLI models
use hote hain, concept same hai: bina source verify kiye jawab
par trust mat karo.

## 3. Cost monitoring and token tracking
`cost_monitor.py` har request ke input/output tokens estimate
karta hai (lagbhag 4 characters = 1 token), per-model price
table se cost nikalta hai, aur total report deta hai. Same
requests saste model (gpt-4o-mini) aur mehange model (gpt-4o)
par compare karke dikhaya hai ki model choice se bill kitna
badal jata hai. Prices example rates hain, real rates provider
ki site se check karne hote hain.

## 4. Documentation and API docs
`API_DOCS.md` me har endpoint ka method, request, response
example aur notes hain. `README.md` me run karne ke steps hain.
Achhi documentation isliye zaroori hai taaki dusra developer
bina code padhe service use kar sake.

## Major Project
`mini-project/` me Student Notes Assistant hai - domain-specific
(student notes) AI assistant jo RAG pipeline, hallucination
check, cost monitoring, evaluation framework (5 test questions)
aur HTML monitoring dashboard ko ek platform me jodta hai.
Technical report `mini-project/REPORT.md` me hai. Fine-tuned
model (Week 3 LoRA config) aur cloud deployment honest demo
hain: real training GPU mangti hai aur code FastAPI-ready hai,
lekin cloud par actually deploy nahi kiya gaya. Local run hi
live demo hai.
