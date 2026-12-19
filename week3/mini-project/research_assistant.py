# Mini Project - AI Research Assistant (multi-agent + function calling)
# Agent 1 searches, Agent 2 summarises, Agent 3 writes the report.
# Function calling connects to an external API (weather demo with fallback).

import json
import urllib.request


def get_weather(city):
    """External API call. Falls back to demo data if offline."""
    try:
        url = f"https://wttr.in/{city}?format=j1"
        with urllib.request.urlopen(url, timeout=5) as response:
            data = json.loads(response.read())
        temp = data["current_condition"][0]["temp_C"]
        return f"Current temperature in {city} is {temp} C."
    except Exception:
        return f"Weather API not reachable, demo: {city} is sunny today."


def search_topic(topic):
    facts = {
        "generative ai": "Generative AI creates text, images and code using large models.",
        "fine-tuning": "Fine-tuning adapts a ready model to a specific task with small data.",
        "agents": "AI agents plan steps and use tools to finish tasks.",
    }
    return facts.get(topic.lower(), f"Basic info about {topic} collected from demo sources.")


TOOLS = {"get_weather": get_weather, "search_topic": search_topic}


def call_function(name, argument):
    print(f"[function call] {name}({argument!r})")
    return TOOLS[name](argument)


def research(topic, city="Nanded"):
    print("Agent 1 (Searcher): searching topic and calling weather API")
    facts = call_function("search_topic", topic)
    weather = call_function("get_weather", city)

    print("Agent 2 (Summariser): summarising findings")
    summary = facts + " " + weather

    print("Agent 3 (Writer): writing structured report")
    report = (
        f"# Research Report: {topic}\n\n"
        f"## Findings\n{facts}\n\n"
        f"## Extra info from API\n{weather}\n\n"
        f"## Summary\n{summary}\n"
    )
    return report


if __name__ == "__main__":
    print()
    print(research("Generative AI"))
