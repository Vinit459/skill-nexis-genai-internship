"""
Simple RAG core - Week 4 helper
Vinit Jadhav, Skill Nexis Generative AI & LLMs Internship

Week 2 me TF-IDF retrieval banaya tha. Week 4 me wahi idea
ek chhote reusable module me rakha hai, taaki FastAPI service
aur major project dono same search use kar sakein.

Honest note: real production me embeddings + vector database
(ChromaDB/Pinecone) use hota hai. Yahan bina API key/package ke
chalane ke liye TF-IDF hai. Flow same hai:
documents -> index -> search -> answer with sources.
"""

import math
import re
from collections import Counter

STOPWORDS = {
    "a", "an", "the", "is", "are", "was", "were", "of", "to", "in",
    "on", "for", "and", "or", "it", "this", "that", "with", "as",
    "by", "at", "from", "be", "can", "what", "how", "why", "when",
    "which", "who", "do", "does", "i", "you", "we", "they", "me",
    "am", "my", "your", "our", "their", "he", "she", "his", "her",
}

# Domain documents: student notes (major project ka domain)
DOCUMENTS = [
    {"id": "doc1", "title": "Python Basics",
     "text": "Python is a simple programming language. Variables store values. "
             "A list stores many items in order. Functions reuse code. "
             "A for loop repeats work for every item in a list."},
    {"id": "doc2", "title": "RAG Notes",
     "text": "RAG means Retrieval Augmented Generation. First the system "
             "searches documents for relevant chunks, then the LLM answers "
             "using only those chunks and gives sources. This reduces "
             "hallucination because the answer is grounded in documents."},
    {"id": "doc3", "title": "LLM Notes",
     "text": "An LLM predicts the next token. Tokens are small pieces of "
             "words. Temperature controls randomness. A prompt is the "
             "instruction given to the model. Fine-tuning trains a model "
             "on domain data. LoRA fine-tuning trains only small extra "
             "layers, the full model stays frozen."},
    {"id": "doc4", "title": "Deployment Notes",
     "text": "FastAPI is a Python web framework for building APIs. "
             "Streaming sends the answer in small chunks so the user "
             "sees words quickly. Deployment means putting the app on a "
             "server so other people can use it."},
    {"id": "doc5", "title": "Exam Tips",
     "text": "Revise notes daily for thirty minutes. Practice previous "
             "year questions. Write short answers in your own words. "
             "Sleep well before the exam day."},
]


def tokenize(text):
    words = re.findall(r"[a-z0-9]+", text.lower())
    return [w for w in words if w not in STOPWORDS]


class TfidfIndex:
    """Very small search index, like a mini vector database."""

    def __init__(self, documents):
        self.documents = documents
        self.doc_tokens = [tokenize(d["text"]) for d in documents]
        self.doc_freq = Counter()
        for tokens in self.doc_tokens:
            for word in set(tokens):
                self.doc_freq[word] += 1
        self.total = len(documents)

    def _idf(self, word):
        return math.log((self.total + 1) / (self.doc_freq.get(word, 0) + 1)) + 1

    def search(self, query, top_k=2):
        q_tokens = tokenize(query)
        results = []
        for doc, tokens in zip(self.documents, self.doc_tokens):
            counts = Counter(tokens)
            score = 0.0
            for word in q_tokens:
                if counts.get(word):
                    score += (counts[word] / len(tokens)) * self._idf(word)
            if score > 0:
                results.append({"id": doc["id"], "title": doc["title"],
                                "text": doc["text"], "score": round(score, 4)})
        results.sort(key=lambda r: r["score"], reverse=True)
        return results[:top_k]


INDEX = TfidfIndex(DOCUMENTS)


def answer_question(question):
    """Extractive demo answer: best matching sentence + sources.

    Real system me yahan LLM retrieved chunks se jawab banata.
    Bina API key ke, hum source ka sabse relevant sentence dete
    hain taaki jawab hamesha grounded rahe.
    """
    hits = INDEX.search(question, top_k=2)
    if not hits:
        return {"answer": "Sorry, this is not available in my notes.",
                "sources": [], "grounded": False}
    q_words = set(tokenize(question))
    best_sentence, best_score = "", -1
    for hit in hits:
        for sentence in re.split(r"(?<=[.!?])\s+", hit["text"]):
            # rare words (list) ko common words (python) se zyada weight
            score = sum(INDEX._idf(w)
                        for w in q_words & set(tokenize(sentence)))
            if score > best_score:
                best_sentence, best_score = sentence, score
    return {"answer": best_sentence,
            "sources": [{"id": h["id"], "title": h["title"],
                         "score": h["score"]} for h in hits],
            "grounded": True}


if __name__ == "__main__":
    for q in ["What is RAG?", "How does LoRA help in fine-tuning?",
              "Who won the cricket match?"]:
        print("Q:", q)
        print("A:", answer_question(q))
        print()
