"""
Cost monitoring and token-usage tracking - Week 4 Task 3
Vinit Jadhav, Skill Nexis Generative AI & LLMs Internship

LLM APIs token ke hisaab se paisa lete hain. Production app me
har request ka token count aur cost log karna zaroori hai, warna
bill surprise de deta hai.

Token estimate: real tokenizer nahi hai yahan, isliye simple
rule use kiya hai - lagbhag 4 characters = 1 token (English ke
liye common approximation). Prices example rates hain per
1 million tokens, real rates provider ki site par check karne
hote hain.
"""

from datetime import datetime

# Example price table: USD per 1 million tokens (input, output)
PRICES = {
    "gpt-4o-mini": {"input": 0.15, "output": 0.60},
    "gpt-4o": {"input": 2.50, "output": 10.00},
    "gemini-1.5-flash": {"input": 0.075, "output": 0.30},
    "demo-local": {"input": 0.0, "output": 0.0},  # our TF-IDF demo
}


def estimate_tokens(text):
    """Rough estimate: about 4 characters per token."""
    return max(1, round(len(text) / 4))


class CostMonitor:
    def __init__(self, model="gpt-4o-mini"):
        self.model = model
        self.log = []

    def record(self, prompt, response, model=None):
        model = model or self.model
        price = PRICES.get(model, PRICES["gpt-4o-mini"])
        in_tokens = estimate_tokens(prompt)
        out_tokens = estimate_tokens(response)
        cost = (in_tokens * price["input"] +
                out_tokens * price["output"]) / 1_000_000
        entry = {
            "time": datetime.now().strftime("%H:%M:%S"),
            "model": model,
            "input_tokens": in_tokens,
            "output_tokens": out_tokens,
            "cost_usd": round(cost, 6),
        }
        self.log.append(entry)
        return entry

    def report(self):
        total_in = sum(e["input_tokens"] for e in self.log)
        total_out = sum(e["output_tokens"] for e in self.log)
        total_cost = sum(e["cost_usd"] for e in self.log)
        lines = [
            "=== Cost Report ===",
            f"Requests: {len(self.log)}",
            f"Input tokens: {total_in}",
            f"Output tokens: {total_out}",
            f"Total tokens: {total_in + total_out}",
            f"Total cost: ${total_cost:.6f} "
            f"(approx Rs {total_cost * 84:.4f})",
        ]
        return "\n".join(lines)


if __name__ == "__main__":
    monitor = CostMonitor()
    samples = [
        ("What is RAG?",
         "RAG searches documents first, then the LLM answers from "
         "those chunks with sources."),
        ("Explain LoRA in simple words",
         "LoRA fine-tunes only small extra layers, the full model "
         "stays frozen, so it needs much less memory."),
        ("What is FastAPI?",
         "FastAPI is a Python web framework for building APIs."),
    ]
    for prompt, response in samples:
        entry = monitor.record(prompt, response)
        print(entry)
    print()
    print(monitor.report())
    print()
    print("Same 3 requests on gpt-4o would cost more:")
    monitor2 = CostMonitor(model="gpt-4o")
    for prompt, response in samples:
        monitor2.record(prompt, response)
    print(monitor2.report())
