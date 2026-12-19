"""
AI-Powered Knowledge Base - Week 2 Mini Project
Vinit Jadhav, Skill Nexis Generative AI & LLMs Internship

Mini Project: Build an AI-powered knowledge base from PDF
documents using LangChain + ChromaDB, with a chat interface
giving grounded answers with source citations.

How this demo works without API keys:
- Reads PDF files from sample_pdfs folder
  (uses pypdf if installed, else a simple text extractor)
- Splits PDF text into small chunks
- Indexes chunks (ChromaDB if installed, else TF-IDF fallback)
- Chat answers come only from PDF chunks, with citations
  showing file name and chunk number

For real setup:
    pip install langchain chromadb pypdf
    # and set OPENAI_API_KEY or GEMINI_API_KEY for LLM answers

Run:
    python knowledge_base.py           # demo questions
    python knowledge_base.py --chat    # chat interface
"""

import os
import re
import sys

# use retrieval.py from parent week2 folder
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from retrieval import TfidfIndex  # noqa: E402


def extract_pdf_text(path):
    """Extract text from a PDF file."""
    try:
        from pypdf import PdfReader

        reader = PdfReader(path)
        return "\n".join(page.extract_text() or "" for page in reader.pages)
    except Exception:
        pass

    # Simple fallback: read text inside ( ... ) Tj operators.
    # Works for simple PDFs like our sample files.
    with open(path, "rb") as f:
        data = f.read().decode("latin-1", errors="ignore")
    lines = re.findall(r"\((.*?)\)\s*Tj", data)
    lines = [line.replace("\\(", "(").replace("\\)", ")") for line in lines]
    return "\n".join(lines)


def chunk_text(text, chunk_size=280):
    """Split text into small chunks, line by line."""
    chunks = []
    current = ""
    for line in text.splitlines():
        line = line.strip()
        if not line:
            continue
        if len(current) + len(line) > chunk_size and current:
            chunks.append(current.strip())
            current = line
        else:
            current = (current + " " + line).strip()
    if current:
        chunks.append(current.strip())
    return chunks


class KnowledgeBase:
    def __init__(self, pdf_folder):
        self.chunks = []  # dicts: id, title(file), source, text
        self.index = TfidfIndex()
        self._load_pdfs(pdf_folder)

    def _load_pdfs(self, pdf_folder):
        pdf_files = sorted(
            f for f in os.listdir(pdf_folder) if f.lower().endswith(".pdf")
        )
        print(f"[Setup] Found {len(pdf_files)} PDF files: {', '.join(pdf_files)}")

        for filename in pdf_files:
            text = extract_pdf_text(os.path.join(pdf_folder, filename))
            for i, chunk in enumerate(chunk_text(text), start=1):
                self.chunks.append({
                    "id": f"{filename}#chunk-{i}",
                    "title": filename,
                    "source": filename,
                    "text": chunk,
                })

        count = self.index.add_documents(self.chunks)
        print(f"[Setup] Indexed {count} chunks from PDFs.")
        print("[Setup] Backend: TF-IDF fallback (ChromaDB can replace this index)")

    def ask(self, question):
        results = self.index.search(question, top_k=2)
        print(f"\nQ: {question}")
        if not results:
            print("A: Sorry, this is not available in my PDF documents.")
            return
        best_chunk = results[0][0]
        print(f"A: {best_chunk['text']}")
        print("Sources:")
        for i, (chunk, score) in enumerate(results, start=1):
            print(f"   [{i}] {chunk['id']} (score {score})")


def main():
    print("=" * 60)
    print("Week 2 Mini Project - PDF Knowledge Base")
    print("=" * 60)

    base_dir = os.path.dirname(os.path.abspath(__file__))
    pdf_folder = os.path.join(base_dir, "sample_pdfs")
    if not os.listdir(pdf_folder):
        print("No PDFs found. Run: python make_sample_pdfs.py")
        return

    kb = KnowledgeBase(pdf_folder)

    if "--chat" in sys.argv:
        print("\nChat started. Ask questions from PDFs (type 'exit' to stop)")
        while True:
            question = input("\nYou: ").strip()
            if question.lower() in ("exit", "quit", ""):
                break
            kb.ask(question)
        return

    demo_questions = [
        "What is RAG retrieval augmented generation?",
        "How should I keep API keys safe?",
        "What does temperature control in LLMs?",
        "What is ChromaDB used for?",
        "Who won the cricket match yesterday?",  # not in PDFs
    ]
    for question in demo_questions:
        kb.ask(question)

    print("\nNote: Last question is outside PDFs, so system says not available.")
    print("This is grounded answering - no made-up information.")


if __name__ == "__main__":
    main()
