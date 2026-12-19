"""
Conversational Memory Demo - Week 2 Task 3
Vinit Jadhav, Skill Nexis Generative AI & LLMs Internship

Task: Implement buffer, summary, and window conversational memory.

In LangChain these are ConversationBufferMemory,
ConversationSummaryMemory and ConversationBufferWindowMemory.
Here I implemented the same ideas in simple Python so the demo
runs without installing anything.
"""

from collections import Counter

from retrieval import tokenize


class BufferMemory:
    """Stores full chat history. Simple, but grows very long."""

    def __init__(self):
        self.messages = []

    def add(self, human, ai):
        self.messages.append(("Human", human))
        self.messages.append(("AI", ai))

    def get_context(self):
        return "\n".join(f"{role}: {text}" for role, text in self.messages)


class WindowMemory:
    """Keeps only the last k human-AI exchanges."""

    def __init__(self, k=2):
        self.k = k
        self.messages = []

    def add(self, human, ai):
        self.messages.append(("Human", human))
        self.messages.append(("AI", ai))
        # keep only last k exchanges = last 2*k messages
        self.messages = self.messages[-2 * self.k:]

    def get_context(self):
        return "\n".join(f"{role}: {text}" for role, text in self.messages)


class SummaryMemory:
    """Compresses old chat into a short summary.

    Real LangChain uses an LLM to write the summary.
    Here I make a simple summary from most common keywords
    plus the first user message, just to show the idea.
    """

    def __init__(self):
        self.summary = ""
        self.recent = []

    def add(self, human, ai):
        self.recent.append((human, ai))
        # when recent chat becomes long, summarize and clear it
        if len(self.recent) >= 3:
            self._summarize()
            self.recent = []

    def _summarize(self):
        all_text = " ".join(h + " " + a for h, a in self.recent)
        keywords = [word for word, _ in Counter(tokenize(all_text)).most_common(6)]
        first_topic = self.recent[0][0]
        new_part = (
            f"User discussed: {first_topic} "
            f"Main keywords: {', '.join(keywords)}."
        )
        self.summary = (self.summary + " " + new_part).strip()

    def get_context(self):
        lines = []
        if self.summary:
            lines.append("Summary so far: " + self.summary)
        for human, ai in self.recent:
            lines.append(f"Human: {human}")
            lines.append(f"AI: {ai}")
        return "\n".join(lines)


# One sample conversation used for all three memory types
CONVERSATION = [
    ("Hi, my name is Vinit and I am learning Python.",
     "Nice to meet you Vinit. Python is a great first language."),
    ("I am doing a Generative AI internship at Skill Nexis.",
     "That is great. Generative AI is a growing field."),
    ("This week I am learning RAG and LangChain.",
     "RAG helps AI answer from your own documents."),
    ("I built Voice Mitra, a voice assistant in Hindi and Marathi.",
     "Voice Mitra sounds useful for people who prefer speaking."),
    ("What should I learn after RAG?",
     "After RAG, learn agents and tools in LangChain."),
]


def main():
    print("=" * 60)
    print("Week 2 Memory Demo - Buffer vs Window vs Summary")
    print("=" * 60)

    buffer_memory = BufferMemory()
    window_memory = WindowMemory(k=2)
    summary_memory = SummaryMemory()

    for human, ai in CONVERSATION:
        buffer_memory.add(human, ai)
        window_memory.add(human, ai)
        summary_memory.add(human, ai)

    print("\n--- 1. BUFFER MEMORY (full history) ---")
    print(buffer_memory.get_context())

    print("\n--- 2. WINDOW MEMORY (only last 2 exchanges) ---")
    print(window_memory.get_context())

    print("\n--- 3. SUMMARY MEMORY (old chat compressed) ---")
    print(summary_memory.get_context())

    print("\nMy understanding:")
    print("- Buffer: best memory, but uses many tokens in long chats.")
    print("- Window: short and cheap, but forgets old details like name.")
    print("- Summary: balance of both, small loss of detail is possible.")


if __name__ == "__main__":
    main()
