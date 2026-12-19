# Task 3 + 4 - Multi-agent system with function calling (demo)
# Three agents: Searcher, Summariser, Writer.
# Function calling: the agent chooses a tool function by name.


# --- tools (functions the LLM can call) ---
def search_web(topic):
    # Demo knowledge instead of real web search
    facts = {
        "python": "Python is popular for AI because of simple syntax and many libraries.",
        "rag": "RAG connects an LLM with documents so answers stay grounded with sources.",
        "lora": "LoRA fine-tunes small adapter layers instead of the full model.",
    }
    return facts.get(topic.lower(), f"No demo facts for {topic} yet.")


def calculator(expression):
    # safe eval only for numbers and basic operators
    allowed = set("0123456789+-*/(). ")
    if not set(expression) <= allowed:
        return "Not allowed"
    return str(eval(expression))


TOOLS = {"search_web": search_web, "calculator": calculator}


def call_function(name, argument):
    """Function calling demo: model picks name + argument, we run it."""
    print(f"[function call] {name}({argument!r})")
    return TOOLS[name](argument)


# --- agents ---
def searcher_agent(topic):
    print("Searcher agent: collecting facts on", topic)
    return call_function("search_web", topic)


def summariser_agent(facts):
    print("Summariser agent: making short summary")
    return "Summary: " + facts


def writer_agent(topic, summary):
    print("Writer agent: writing report")
    return f"# Report on {topic}\n\n{summary}\n"


if __name__ == "__main__":
    topic = "RAG"
    facts = searcher_agent(topic)
    summary = summariser_agent(facts)
    report = writer_agent(topic, summary)
    print()
    print(report)
    print("Calculator tool demo:", call_function("calculator", "45*12+30"))
