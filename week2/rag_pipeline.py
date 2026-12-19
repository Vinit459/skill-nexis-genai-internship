"""
RAG Pipeline - Week 2 Task 1 and 2
Vinit Jadhav, Skill Nexis Generative AI & LLMs Internship

Task 1: Set up ChromaDB or Pinecone and index 50+ documents
Task 2: Build a LangChain RAG pipeline answering from documents

How this file works:
- If chromadb is installed, it creates a local ChromaDB collection
  and indexes all 54 sample documents in it.
- If chromadb is not installed, it uses my simple TF-IDF index
  from retrieval.py as a fallback, so the demo still runs.
- Answer generation: if OPENAI_API_KEY or GEMINI_API_KEY is set,
  a real LLM could be called here. In demo mode the answer is
  made from the top retrieved document itself (extractive answer),
  with source citations. This is practice output, not real LLM text.

Install for real setup:
    pip install chromadb langchain

Run:
    python rag_pipeline.py          # demo questions
    python rag_pipeline.py --chat   # ask your own questions
"""

import os
import sys

from documents import get_sample_documents
from retrieval import TfidfIndex


class RagPipeline:
    def __init__(self):
        self.documents = get_sample_documents()
        self.backend = "tfidf-fallback"
        self.collection = None
        self.index = TfidfIndex()
        self._setup()

    def _setup(self):
        # Try real ChromaDB first (Task 1)
        try:
            import chromadb

            client = chromadb.Client()
            self.collection = client.get_or_create_collection("week2_docs")
            self.collection.upsert(
                ids=[d["id"] for d in self.documents],
                documents=[d["text"] for d in self.documents],
                metadatas=[
                    {"title": d["title"], "source": d["source"]}
                    for d in self.documents
                ],
            )
            self.backend = "chromadb"
            print(f"[Setup] ChromaDB ready. Indexed {len(self.documents)} documents.")
        except Exception:
            # Fallback so demo runs without any installation
            count = self.index.add_documents(self.documents)
            print(f"[Setup] ChromaDB not installed, using TF-IDF fallback index.")
            print(f"[Setup] Indexed {count} documents.")

    def retrieve(self, question, top_k=3):
        """Search the index and return (document, score) pairs."""
        if self.backend == "chromadb":
            result = self.collection.query(query_texts=[question], n_results=top_k)
            found = []
            for doc_id, text, meta, distance in zip(
                result["ids"][0],
                result["documents"][0],
                result["metadatas"][0],
                result["distances"][0],
            ):
                doc = {
                    "id": doc_id,
                    "title": meta["title"],
                    "source": meta["source"],
                    "text": text,
                }
                found.append((doc, round(1 - distance, 3)))
            return found
        return self.index.search(question, top_k=top_k)

    def answer(self, question):
        """RAG answer: retrieve first, then answer only from documents."""
        results = self.retrieve(question, top_k=3)
        if not results:
            return "Sorry, I could not find this in my documents.", []

        # In real LangChain RAG, these chunks go into a prompt like:
        # "Answer using only this context: {context} Question: {question}"
        # Here demo answer uses the best matching document directly.
        best_doc = results[0][0]
        answer_text = best_doc["text"]
        citations = [
            f"[{i}] {doc['title']} ({doc['id']}, score {score})"
            for i, (doc, score) in enumerate(results, start=1)
        ]
        return answer_text, citations

    def ask(self, question):
        answer_text, citations = self.answer(question)
        print(f"\nQ: {question}")
        print(f"A: {answer_text}")
        if citations:
            print("Sources:")
            for citation in citations:
                print("   " + citation)


def main():
    print("=" * 60)
    print("Week 2 RAG Pipeline Demo - Vinit Jadhav")
    print("=" * 60)
    rag = RagPipeline()

    if "--chat" in sys.argv:
        print("\nAsk questions (type 'exit' to stop)")
        while True:
            question = input("\nYour question: ").strip()
            if question.lower() in ("exit", "quit", ""):
                break
            rag.ask(question)
        return

    demo_questions = [
        "What is RAG and why is it useful?",
        "Difference between buffer memory and summary memory?",
        "What is ChromaDB vector database?",
        "Why should an agent use a calculator tool?",
        "What is overfitting?",
    ]
    for question in demo_questions:
        rag.ask(question)

    if not (os.getenv("OPENAI_API_KEY") or os.getenv("GEMINI_API_KEY")):
        print("\nNote: No API key found, answers are extractive demo answers")
        print("from retrieved documents. With a key, an LLM would write")
        print("the final answer from the same retrieved context.")


if __name__ == "__main__":
    main()
