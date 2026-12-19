# Week 2 Assignment - RAG & LangChain

**Name:** Vinit Jadhav
**Internship:** Skill Nexis Generative AI & LLMs Internship
**Week:** 2 - RAG & LangChain

## Introduction

In Week 1 I learned GenAI basics and prompt engineering.
In Week 2 I learned how to make AI answer from our own documents.
This is called RAG - Retrieval Augmented Generation.

Simple meaning: first search relevant documents, then give those
documents to the LLM, and ask it to answer only from them.
This reduces hallucination and we can also show sources.

## Task 1: ChromaDB setup and index 50+ documents

File: `rag_pipeline.py`, documents in `documents.py`

- I created 54 short sample documents on AI, ML, Python,
  LangChain, memory, agents and related topics.
- Setup command for real project:

```bash
pip install chromadb langchain
```

- If ChromaDB is installed, code creates a local collection
  named `week2_docs` and indexes all 54 documents with id,
  text and metadata (title, source).
- On my laptop ChromaDB was not installed, so I also made a
  small TF-IDF index in `retrieval.py` as fallback.
  TF-IDF gives more weight to rare important words.
  It is not as smart as embeddings, but demo runs without
  any installation or API key.

Output:

```text
[Setup] ChromaDB not installed, using TF-IDF fallback index.
[Setup] Indexed 54 documents.
```

ChromaDB vs Pinecone in my understanding:
- ChromaDB: open-source, runs locally, good for learning.
- Pinecone: cloud service, needs API key, good for big online apps.

## Task 2: LangChain RAG pipeline

File: `rag_pipeline.py`

Flow of my pipeline:

1. User asks a question.
2. System searches index and finds top 3 matching documents.
3. In real LangChain RAG, these chunks go into a prompt:
   "Answer using only this context: {context} Question: {question}"
4. Answer is shown with source citations.

In demo mode there is no API key, so answer is taken directly
from the best matching document (extractive answer).
With OpenAI/Gemini key, LLM would write final answer from
the same retrieved context.

Example output:

```text
Q: What is RAG and why is it useful?
A: RAG reduces hallucination because the model answers from real
   documents and can show sources. It also works with private
   or latest data.
Sources:
   [1] Why RAG is useful (doc-17, score 0.668)
   [2] What is RAG (doc-16, score 0.363)
   [3] Fine-tuning vs RAG (doc-31, score 0.246)

Q: What is ChromaDB vector database?
A: ChromaDB is an open-source vector database that runs locally
   in Python. We add documents with ids and query them with
   text or embeddings.
Sources:
   [1] ChromaDB basics (doc-19, score 0.514)
```

## Task 3: Buffer, summary and window memory

File: `memory_demo.py`

Chatbots need memory, otherwise they forget previous messages.
I implemented all three memory types and tested with same
5-message conversation about me and my internship.

1. **Buffer memory** - stores full chat history.
   Best memory, but long chats use many tokens.
2. **Window memory (k=2)** - keeps only last 2 exchanges.
   Short and cheap, but forgets old details like my name.
3. **Summary memory** - old chat is compressed into summary.
   Real LangChain uses LLM for summary. In my demo I made
   simple keyword-based summary to show the idea.

Example output (window memory):

```text
--- 2. WINDOW MEMORY (only last 2 exchanges) ---
Human: I built Voice Mitra, a voice assistant in Hindi and Marathi.
AI: Voice Mitra sounds useful for people who prefer speaking.
Human: What should I learn after RAG?
AI: After RAG, learn agents and tools in LangChain.
```

## Task 4: Agent with 3 custom tools

File: `agent_tools.py`

Tools I created:

1. **Calculator tool** - exact maths using safe calculation
   (no `eval()`, because LLMs can make arithmetic mistakes).
2. **Web search tool** - for latest information.
   Demo mode gives sample results. Real tool would call
   a search API like Tavily or SerpAPI.
3. **Document retrieval tool** - searches our 54 documents
   and returns matching pieces with document ids.

In real LangChain, LLM decides which tool to call from tool
names and descriptions. In demo, my simple agent uses rules
and follows same flow: Thought -> Action -> Observation ->
Final Answer.

Example output:

```text
Question: What is 45 * 12 + 30?
Thought: This is a maths question, I should use calculator.
Action: calculator('45 * 12 + 30')
Observation: 45 * 12 + 30 = 570
Final Answer: 45 * 12 + 30 = 570

Question: What is summary memory in LangChain?
Thought: This can be answered from our documents.
Action: document_retrieval('What is summary memory in LangChain?')
Observation: [doc-29] Summary memory: Summary memory compresses
old conversation into a short summary...
```

## Mini Project: AI-powered PDF Knowledge Base

Folder: `mini-project/`

- 3 sample PDF files: GenAI notes, RAG/LangChain notes,
  Python basics notes.
- Code reads PDFs, splits text into chunks, indexes chunks.
- Chat interface answers only from PDF content.
- Every answer shows citations: file name + chunk number.
- If question is outside PDFs, system clearly says
  not available. This is grounded answering.

Example output:

```text
[Setup] Found 3 PDF files: genai_notes.pdf,
        python_basics_notes.pdf, rag_langchain_notes.pdf
[Setup] Indexed 6 chunks from PDFs.

Q: How should I keep API keys safe?
A: API keys should be kept in environment variables and
   never shared on public GitHub.
Sources:
   [1] python_basics_notes.pdf#chunk-2 (score 0.286)

Q: Who won the cricket match yesterday?
A: Sorry, this is not available in my PDF documents.
```

## Conclusion

This week I understood the full RAG flow: documents, chunking,
indexing, retrieval, grounded answer and citations. I also
learned three memory types and how agents use tools.

I am still a beginner in Python, so demo mode uses TF-IDF
fallback instead of real embeddings. Next step for me is to
install ChromaDB and LangChain properly and connect a real
LLM API to the same pipeline.
