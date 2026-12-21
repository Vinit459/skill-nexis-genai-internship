"""
Deploy a RAG chatbot as a web service - Week 4 Task 1
Vinit Jadhav, Skill Nexis Generative AI & LLMs Internship

FastAPI app with streaming responses. Agar fastapi installed hai
to real FastAPI chalta hai:

    pip install fastapi uvicorn
    uvicorn fastapi_rag_service:app --reload

Agar fastapi installed nahi hai to stdlib http.server fallback
chalta hai, taaki bina package ke bhi demo ho sake:

    python fastapi_rag_service.py --serve   (http://localhost:8000)
    python fastapi_rag_service.py --demo    (bina server, test mode)

Endpoints:
    GET  /health          service zinda hai ya nahi
    POST /ask             {"question": "..."} -> answer + sources
    GET  /ask/stream?q=   jawab chunks me stream hota hai
    GET  /usage           cost monitor ka report

Streaming ka matlab: pura jawab banne ka wait nahi, words
chhote chunks me turant bhejte hain, jaise ChatGPT me dikhta hai.
"""

import json
import sys
import time

from cost_monitor import CostMonitor
from hallucination_check import check_answer
from rag_core import answer_question

monitor = CostMonitor(model="demo-local")


def ask(question):
    """One full RAG request: answer + sources + hallucination check."""
    result = answer_question(question)
    check = check_answer(result["answer"])
    usage = monitor.record(question, result["answer"])
    return {
        "question": question,
        "answer": result["answer"],
        "sources": result["sources"],
        "grounded": result["grounded"],
        "hallucination_score": check["score"],
        "verdict": check["verdict"],
        "usage": usage,
    }


def stream_answer(question):
    """Yield the answer word by word, like LLM streaming."""
    result = answer_question(question)
    for word in result["answer"].split():
        yield word + " "
    yield "\n[sources: " + ", ".join(
        s["title"] for s in result["sources"]) + "]"


# ---------------- FastAPI version (agar installed ho) ----------------
try:
    from fastapi import FastAPI
    from fastapi.responses import StreamingResponse
    from pydantic import BaseModel

    app = FastAPI(title="Vinit RAG Chatbot Service", version="1.0")

    class AskRequest(BaseModel):
        question: str

    @app.get("/health")
    def health():
        return {"status": "ok", "service": "rag-chatbot"}

    @app.post("/ask")
    def ask_endpoint(req: AskRequest):
        return ask(req.question)

    @app.get("/ask/stream")
    def ask_stream(q: str):
        def gen():
            for chunk in stream_answer(q):
                yield chunk
                time.sleep(0.05)  # demo delay, real LLM me token time
        return StreamingResponse(gen(), media_type="text/plain")

    @app.get("/usage")
    def usage():
        return {"report": monitor.report(), "log": monitor.log}

    HAS_FASTAPI = True
except ImportError:
    HAS_FASTAPI = False


# ---------------- stdlib fallback server ----------------
def serve_stdlib(port=8000):
    from http.server import BaseHTTPRequestHandler, HTTPServer
    from urllib.parse import parse_qs, urlparse

    class Handler(BaseHTTPRequestHandler):
        def _send(self, body, content_type="application/json"):
            data = body.encode() if isinstance(body, str) else body
            self.send_response(200)
            self.send_header("Content-Type", content_type)
            self.end_headers()
            self.wfile.write(data)

        def do_GET(self):
            parsed = urlparse(self.path)
            if parsed.path == "/health":
                self._send(json.dumps({"status": "ok",
                                       "service": "rag-chatbot",
                                       "mode": "stdlib fallback"}))
            elif parsed.path == "/ask/stream":
                q = parse_qs(parsed.query).get("q", [""])[0]
                self.send_response(200)
                self.send_header("Content-Type", "text/plain")
                self.end_headers()
                for chunk in stream_answer(q):  # chunk by chunk bhejo
                    self.wfile.write(chunk.encode())
                    self.wfile.flush()
                    time.sleep(0.05)
            elif parsed.path == "/usage":
                self._send(json.dumps({"report": monitor.report(),
                                       "log": monitor.log}))
            else:
                self._send(json.dumps({"error": "not found"}))

        def do_POST(self):
            if urlparse(self.path).path == "/ask":
                length = int(self.headers.get("Content-Length", 0))
                body = json.loads(self.rfile.read(length) or b"{}")
                self._send(json.dumps(ask(body.get("question", ""))))
            else:
                self._send(json.dumps({"error": "not found"}))

        def log_message(self, *args):
            pass  # terminal saaf rakho

    print(f"RAG service (stdlib fallback) on http://localhost:{port}")
    print("Try: /health  /ask/stream?q=What+is+RAG  /usage")
    HTTPServer(("localhost", port), Handler).serve_forever()


def demo():
    print("FastAPI installed:", HAS_FASTAPI,
          "(nahi hai to stdlib fallback ready hai)")
    print()
    print("POST /ask demo:")
    print(json.dumps(ask("What is RAG?"), indent=2))
    print()
    print("GET /ask/stream demo (chunks me jawab):")
    for chunk in stream_answer("How does LoRA help in fine-tuning?"):
        print(repr(chunk))
    print()
    print(monitor.report())


if __name__ == "__main__":
    if "--serve" in sys.argv:
        if HAS_FASTAPI:
            import uvicorn
            uvicorn.run(app, host="localhost", port=8000)
        else:
            serve_stdlib()
    else:
        demo()
