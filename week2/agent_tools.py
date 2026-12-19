"""
LangChain Agent with 3 Custom Tools - Week 2 Task 4
Vinit Jadhav, Skill Nexis Generative AI & LLMs Internship

Task: Create a LangChain agent with 3 custom tools:
1. Web search tool
2. Calculator tool
3. Document retrieval tool

In real LangChain, an LLM reads tool names/descriptions and
decides which tool to call. Here, to run without API key, I made
a simple rule-based agent that follows the same flow:
Thought -> Action (tool) -> Observation -> Final Answer.
The tool functions below can be wrapped with LangChain @tool
decorator directly when langchain is installed.
"""

import ast
import operator
import re

from documents import get_sample_documents
from retrieval import TfidfIndex

# ---------------- Tool 1: Calculator ----------------

_OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Mod: operator.mod,
    ast.Pow: operator.pow,
    ast.USub: operator.neg,
}


def _safe_eval(node):
    """Evaluate maths safely without using eval()."""
    if isinstance(node, ast.Expression):
        return _safe_eval(node.body)
    if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
        return node.value
    if isinstance(node, ast.BinOp) and type(node.op) in _OPERATORS:
        return _OPERATORS[type(node.op)](
            _safe_eval(node.left), _safe_eval(node.right)
        )
    if isinstance(node, ast.UnaryOp) and type(node.op) in _OPERATORS:
        return _OPERATORS[type(node.op)](_safe_eval(node.operand))
    raise ValueError("Only simple maths is allowed")


def calculator_tool(expression):
    """Useful for exact maths calculations. Input: maths expression."""
    try:
        result = _safe_eval(ast.parse(expression, mode="eval"))
        return f"{expression} = {result}"
    except Exception:
        return f"Could not calculate: {expression}"


# ---------------- Tool 2: Web Search (demo) ----------------

# In real project this tool calls a search API like Tavily/SerpAPI.
# Demo mode returns sample results so no API key is needed.
_DEMO_WEB_RESULTS = {
    "langchain": "LangChain latest version adds LCEL chains and better agent tools. (demo result)",
    "chromadb": "ChromaDB is an open-source embedding database for AI apps. (demo result)",
    "python": "Python latest stable release is available on python.org. (demo result)",
}


def web_search_tool(query):
    """Useful for latest information from the internet. Input: search query."""
    query_lower = query.lower()
    for keyword, result in _DEMO_WEB_RESULTS.items():
        if keyword in query_lower:
            return result
    return f"No demo web result for '{query}'. Real tool would search the internet here."


# ---------------- Tool 3: Document Retrieval ----------------

_index = TfidfIndex()
_index.add_documents(get_sample_documents())


def document_retrieval_tool(query):
    """Useful for questions from our own documents. Input: question."""
    results = _index.search(query, top_k=2)
    if not results:
        return "No matching document found."
    lines = []
    for doc, score in results:
        lines.append(f"[{doc['id']}] {doc['title']}: {doc['text']} (score {score})")
    return "\n".join(lines)


TOOLS = {
    "calculator": calculator_tool,
    "web_search": web_search_tool,
    "document_retrieval": document_retrieval_tool,
}


# ---------------- Simple Agent ----------------

class SimpleAgent:
    """Rule-based demo agent. Real LangChain agent uses LLM for this decision."""

    def run(self, question):
        print(f"\nQuestion: {question}")

        # Decide tool: maths expression?
        maths = re.search(
            r"\d+(?:\.\d+)?(?:\s*[\+\-\*/%]\s*\d+(?:\.\d+)?)+", question
        )
        has_maths = bool(maths)

        if has_maths:
            expression = maths.group().strip()
            print("Thought: This is a maths question, I should use calculator.")
            print(f"Action: calculator('{expression}')")
            observation = calculator_tool(expression)
        elif "search" in question.lower() or "latest" in question.lower():
            print("Thought: User wants latest/search information, use web search.")
            print(f"Action: web_search('{question}')")
            observation = web_search_tool(question)
        else:
            print("Thought: This can be answered from our documents.")
            print(f"Action: document_retrieval('{question}')")
            observation = document_retrieval_tool(question)

        print(f"Observation: {observation}")
        print(f"Final Answer: {observation.splitlines()[0]}")
        return observation


def main():
    print("=" * 60)
    print("Week 2 Agent Demo - 3 Custom Tools")
    print("=" * 60)
    agent = SimpleAgent()
    demo_questions = [
        "What is 45 * 12 + 30?",
        "Search latest news about LangChain",
        "What is summary memory in LangChain?",
        "Calculate 1000 / 8 - 25",
        "Why is RAG useful for chatbots?",
    ]
    for question in demo_questions:
        agent.run(question)

    print("\nNote: Demo agent uses simple rules. In LangChain, the LLM")
    print("itself decides the tool from tool names and descriptions.")


if __name__ == "__main__":
    main()
