# Mini Project - AI Research Assistant

Multi-agent system with function calling.

- Agent 1 (Searcher): searches the topic and calls an external weather API
- Agent 2 (Summariser): summarises the findings
- Agent 3 (Writer): writes a structured report

Function calling means the model chooses a tool by name, like
`get_weather("Nanded")`, and the program runs that function.
If the API is not reachable, demo data is used so the program still runs.

Run: `python research_assistant.py`
