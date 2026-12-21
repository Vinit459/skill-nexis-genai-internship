"""
Hallucination detection - Week 4 Task 2
Vinit Jadhav, Skill Nexis Generative AI & LLMs Internship

Idea simple hai: LLM ka jawab source documents se cross-check karo.
Jawab ke important words agar sources me milte hain to supported,
nahi milte to unsupported (hallucination ka signal).

Ye ek simple word-overlap checker hai. Real production me
semantic similarity / NLI models use hote hain, lekin concept
same hai: jawab ko source se verify karo, bina source ke trust
mat karo.
"""

from rag_core import DOCUMENTS, tokenize


def check_answer(answer, sources=None):
    """Return supported score between 0 and 1 with word lists."""
    if sources is None:
        sources = DOCUMENTS
    source_words = set()
    for doc in sources:
        source_words.update(tokenize(doc["text"]))
    answer_words = tokenize(answer)
    if not answer_words:
        return {"score": 0.0, "supported": [], "unsupported": [],
                "verdict": "empty answer"}
    supported = [w for w in answer_words if w in source_words]
    unsupported = [w for w in answer_words if w not in source_words]
    score = round(len(supported) / len(answer_words), 2)
    if score >= 0.8:
        verdict = "grounded - answer matches sources"
    elif score >= 0.5:
        verdict = "partially supported - check manually"
    else:
        verdict = "likely hallucination - most words not in sources"
    return {"score": score, "supported": sorted(set(supported)),
            "unsupported": sorted(set(unsupported)), "verdict": verdict}


if __name__ == "__main__":
    tests = [
        # grounded answer (notes se liya hua)
        "RAG searches documents for relevant chunks and the LLM answers "
        "using only those chunks with sources.",
        # hallucinated answer (notes me hai hi nahi)
        "RAG was invented by NASA in 1969 to talk to astronauts on "
        "the moon using quantum satellites.",
        # partially supported
        "A Python list stores many items and NASA uses Python for rockets.",
    ]
    for ans in tests:
        result = check_answer(ans)
        print("Answer:", ans)
        print("Score:", result["score"], "|", result["verdict"])
        print("Unsupported words:", result["unsupported"])
        print()
