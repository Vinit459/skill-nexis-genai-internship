# Week 2 Assignment - RAG & LangChain

**Vinit Jadhav**
Skill Nexis Generative AI & LLMs Internship
Week 2: RAG & LangChain

## Tasks done

1. **ChromaDB setup and indexing 50+ documents** - `rag_pipeline.py`
   - 54 sample documents from `documents.py` are indexed.
   - If ChromaDB is installed, it creates a local ChromaDB collection.
   - If not installed, my simple TF-IDF index (`retrieval.py`) is used
     as fallback so demo runs on any laptop without API key.
2. **LangChain RAG pipeline** - `rag_pipeline.py`
   - Question -> search documents -> answer from documents -> sources.
3. **Buffer, summary and window memory** - `memory_demo.py`
4. **Agent with 3 custom tools** - `agent_tools.py`
   - Web search tool, calculator tool, document retrieval tool.
5. **Mini Project: PDF Knowledge Base** - `mini-project/knowledge_base.py`
   - Chat with PDF documents, grounded answers with source citations.

Full explanation is in `week2-assignment.md`.

## How to run

No installation needed for demo mode (only Python):

```bash
cd week2
python rag_pipeline.py
python memory_demo.py
python agent_tools.py
cd mini-project
python knowledge_base.py
```

Chat mode (ask your own questions):

```bash
python rag_pipeline.py --chat
cd mini-project
python knowledge_base.py --chat
```

For real ChromaDB + LangChain setup:

```bash
pip install chromadb langchain pypdf
```

## Example output

```text
[Setup] ChromaDB not installed, using TF-IDF fallback index.
[Setup] Indexed 54 documents.

Q: What is RAG and why is it useful?
A: RAG reduces hallucination because the model answers from real
   documents and can show sources. It also works with private
   or latest data.
Sources:
   [1] Why RAG is useful (doc-17, score 0.668)
   [2] What is RAG (doc-16, score 0.363)
```

## Honest note

I am a beginner and still learning Python. Demo mode uses TF-IDF
search and extractive answers instead of real embeddings and LLM,
so it runs without API keys. The full RAG flow is same as real
LangChain + ChromaDB project. With an API key, the retrieved
chunks would be sent to the LLM to write the final answer.
