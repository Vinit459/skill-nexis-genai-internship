"""
Simple TF-IDF retrieval - Week 2 helper
Vinit Jadhav, Skill Nexis Generative AI & LLMs Internship

Why this file?
In real RAG we use embeddings + a vector database like ChromaDB.
But ChromaDB / LangChain may not be installed on every laptop,
and embeddings need a model or API key.

So for practice I made a small TF-IDF search using only Python
standard library. TF-IDF gives more weight to rare, important
words in a document. It is not as smart as embeddings, but the
full RAG flow (index -> search -> answer with sources) stays same.
"""

import math
import re
from collections import Counter

# small stopword list, these words are not very useful for search
STOPWORDS = {
    "a", "an", "the", "is", "are", "was", "were", "of", "to", "in",
    "on", "for", "and", "or", "it", "this", "that", "with", "as",
    "by", "at", "from", "be", "can", "what", "how", "why", "when",
    "which", "who", "do", "does", "i", "you", "we", "they", "me",
    "am", "my", "your", "our", "their", "he", "she", "his", "her",
    "should", "would", "could", "will", "shall", "may", "might",
    "about", "into", "than", "then", "so", "such", "only", "also",
    "help", "helps", "use", "used", "using", "make", "made",
}


def tokenize(text):
    """Convert text into small lowercase words."""
    words = re.findall(r"[a-z0-9]+", text.lower())
    return [w for w in words if w not in STOPWORDS]


class TfidfIndex:
    """A very small search index, like a mini vector database."""

    def __init__(self):
        self.documents = []      # list of dicts: id, title, source, text
        self.doc_vectors = []    # tf-idf vector for every document
        self.idf = {}            # word -> idf value

    def add_documents(self, documents):
        self.documents = documents
        # title words are repeated so title match gets more weight
        token_lists = [
            tokenize((d["title"] + " ") * 3 + d["text"]) for d in documents
        ]

        # document frequency: in how many documents does a word come?
        df = Counter()
        for tokens in token_lists:
            for word in set(tokens):
                df[word] += 1

        total = len(documents)
        self.idf = {
            word: math.log((total + 1) / (count + 1)) + 1
            for word, count in df.items()
        }

        self.doc_vectors = [self._make_vector(tokens) for tokens in token_lists]
        return len(self.documents)

    def _make_vector(self, tokens):
        counts = Counter(tokens)
        vector = {}
        for word, count in counts.items():
            if word in self.idf:
                vector[word] = (1 + math.log(count)) * self.idf[word]
        # normalize vector length so cosine similarity works nicely
        length = math.sqrt(sum(v * v for v in vector.values())) or 1.0
        return {word: value / length for word, value in vector.items()}

    def search(self, query, top_k=3):
        """Return top_k documents most similar to the query."""
        query_vector = self._make_vector(tokenize(query))
        results = []
        for doc, doc_vector in zip(self.documents, self.doc_vectors):
            score = sum(
                value * doc_vector.get(word, 0.0)
                for word, value in query_vector.items()
            )
            if score > 0:
                results.append((doc, round(score, 3)))
        results.sort(key=lambda item: item[1], reverse=True)
        return results[:top_k]
