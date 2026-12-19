# Mini Project - AI-Powered PDF Knowledge Base

**Vinit Jadhav**
Skill Nexis Generative AI & LLMs Internship, Week 2 Mini Project

## What it does

- Reads PDF documents from `sample_pdfs/` folder (3 sample PDFs)
- Splits PDF text into small chunks
- Indexes chunks for search
  (ChromaDB in real setup, TF-IDF fallback in demo mode)
- Chat interface answers questions only from PDF content
- Every answer shows source citations: file name + chunk number
- If answer is not in PDFs, it says not available instead of
  making up information (grounded answering)

## How to run

```bash
cd mini-project
python knowledge_base.py          # demo questions
python knowledge_base.py --chat   # chat with PDFs
```

Sample PDFs are already created. To create them again:

```bash
python make_sample_pdfs.py
```

You can also put your own PDF files in `sample_pdfs/` folder.
For real PDFs, install pypdf:

```bash
pip install pypdf langchain chromadb
```

## Example output

```text
[Setup] Found 3 PDF files: genai_notes.pdf, python_basics_notes.pdf,
        rag_langchain_notes.pdf
[Setup] Indexed 6 chunks from PDFs.

Q: What is RAG retrieval augmented generation?
A: RAG and LangChain Notes RAG means Retrieval Augmented
   Generation. It searches documents first, then answers
   from them...
Sources:
   [1] rag_langchain_notes.pdf#chunk-1 (score 0.429)

Q: Who won the cricket match yesterday?
A: Sorry, this is not available in my PDF documents.
```

## What I learned

- PDF text extraction and chunking
- Why citations are important for trust
- Grounded answers reduce hallucination
- Same flow works with LangChain + ChromaDB + LLM in real project
