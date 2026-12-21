"""
Major Project: Student Notes Assistant (production-style platform)
Vinit Jadhav, Skill Nexis Generative AI & LLMs Internship, Week 4

Domain-specific AI assistant jo Week 2-4 ki saari cheezein
ek jagah jodta hai:
  - RAG pipeline (rag_core: TF-IDF retrieval + grounded answer)
  - Hallucination check (har jawab source se verify)
  - Cost monitoring (har request ke tokens + cost)
  - Evaluation framework (test questions par score)
  - Monitoring dashboard (HTML report generate hoti hai)

Honest notes:
  - Fine-tuned model: Week 3 me LoRA config + dataset ready hai,
    real training GPU mangti hai, isliye yahan model demo hai.
  - Cloud deployment: code FastAPI service ke roop me ready hai
    (fastapi_rag_service.py), real cloud par deploy nahi kiya.
    Local run hi live demo hai.
  - LLM ki jagah extractive demo answer hai (bina API key),
    taaki jawab hamesha notes se grounded rahe.
"""

import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from cost_monitor import CostMonitor
from hallucination_check import check_answer
from rag_core import answer_question

monitor = CostMonitor(model="demo-local")
history = []


def ask(question):
    result = answer_question(question)
    check = check_answer(result["answer"])
    usage = monitor.record(question, result["answer"])
    entry = {"question": question, "answer": result["answer"],
             "sources": [s["title"] for s in result["sources"]],
             "grounded": result["grounded"],
             "hallucination_score": check["score"],
             "verdict": check["verdict"] if result["grounded"] else "refused - not in notes, no hallucination", "usage": usage}
    history.append(entry)
    return entry


# Evaluation framework: known questions + expected keywords
EVAL_SET = [
    ("What is RAG?", ["retrieval", "generation"]),
    ("What does temperature control?", ["randomness"]),
    ("How does LoRA fine-tuning work?", ["small", "layers"]),
    ("What is FastAPI?", ["web", "framework"]),
    ("How should I revise for exams?", ["daily", "minutes"]),
]


def evaluate():
    passed = 0
    rows = []
    for question, keywords in EVAL_SET:
        entry = ask(question)
        ok = all(k in entry["answer"].lower() for k in keywords)
        passed += ok
        rows.append((question, "PASS" if ok else "FAIL",
                     entry["hallucination_score"]))
    return passed, len(EVAL_SET), rows


def make_dashboard(path=None):
    """Simple monitoring dashboard as an HTML file."""
    if path is None:
        path = os.path.join(os.path.dirname(__file__), "dashboard.html")
    total_tokens = sum(e["usage"]["input_tokens"] +
                       e["usage"]["output_tokens"] for e in history)
    avg_score = (sum(e["hallucination_score"] for e in history)
                 / len(history)) if history else 0
    rows = "".join(
        f"<tr><td>{e['question']}</td><td>{e['answer']}</td>"
        f"<td>{', '.join(e['sources']) or '-'}</td>"
        f"<td>{e['hallucination_score']}</td></tr>"
        for e in history)
    html = f"""<!DOCTYPE html>
<html><head><title>Student Notes Assistant - Dashboard</title></head>
<body style="font-family:sans-serif;max-width:800px;margin:20px auto">
<h1>Student Notes Assistant - Monitoring Dashboard</h1>
<p>Requests: {len(history)} | Total tokens (est.): {total_tokens} |
Average grounded score: {avg_score:.2f}</p>
<pre>{monitor.report()}</pre>
<table border="1" cellpadding="6" cellspacing="0">
<tr><th>Question</th><th>Answer</th><th>Sources</th><th>Score</th></tr>
{rows}
</table>
<p>Demo mode: TF-IDF retrieval + extractive answers, no API key.</p>
</body></html>"""
    with open(path, "w") as f:
        f.write(html)
    return path


if __name__ == "__main__":
    print("=== Student Notes Assistant (Major Project demo) ===")
    for q in ["What is RAG?", "What is a Python list?",
              "Who won the cricket match?"]:
        e = ask(q)
        print(f"\nQ: {q}\nA: {e['answer']}")
        print(f"Sources: {e['sources']} | Score: "
              f"{e['hallucination_score']} | {e['verdict']}")

    print("\n=== Evaluation ===")
    passed, total, rows = evaluate()
    for question, status, score in rows:
        print(f"{status}  score={score}  {question}")
    print(f"Result: {passed}/{total} passed")

    print("\n" + monitor.report())
    path = make_dashboard()
    print(f"\nDashboard generated: {path}")
