"""
AI Writing Assistant - Week 1 Mini Project
Vinit Jadhav, Skill Nexis Generative AI & LLMs Internship

This app helps in 4 writing tasks:
1. Blog writing
2. Email drafting
3. Code explanation
4. Social media posts

How it works:
- If OPENAI_API_KEY or GEMINI_API_KEY is set in environment,
  it will try to use that API.
- If no API key is there, it runs in DEMO mode and gives a
  sample formatted output using prompt templates.
  Demo mode is only for practice, it is not real AI output.

Run:
    python main.py
    python main.py --demo
"""

import os
import sys
import textwrap


# ---------------- Prompt Templates ----------------

TEMPLATES = {
    "blog": {
        "name": "Blog Writing",
        "system": "You are a friendly blog writer. Write in simple English with headings.",
        "template": (
            "Write a short blog post on the topic: {topic}\n"
            "Tone: {tone}\n"
            "Length: about {length} words.\n"
            "Use a catchy title, introduction, 3 main points and a conclusion."
        ),
    },
    "email": {
        "name": "Email Drafting",
        "system": "You are a professional email writer. Keep the email polite and short.",
        "template": (
            "Write an email about: {topic}\n"
            "Tone: {tone}\n"
            "Length: about {length} words.\n"
            "Include subject line, greeting, main message and closing."
        ),
    },
    "code": {
        "name": "Code Explanation",
        "system": "You are a coding teacher. Explain code in very simple words for a beginner.",
        "template": (
            "Explain this code/topic for a beginner: {topic}\n"
            "Tone: {tone}\n"
            "Length: about {length} words.\n"
            "Explain step by step with one small example."
        ),
    },
    "social": {
        "name": "Social Media Post",
        "system": "You are a social media writer. Write short and catchy posts with hashtags.",
        "template": (
            "Write a social media post about: {topic}\n"
            "Tone: {tone}\n"
            "Length: about {length} words.\n"
            "Add 3-5 hashtags at the end."
        ),
    },
}


def build_prompt(task, topic, tone="friendly", length=150):
    """Make final prompt from template."""
    data = TEMPLATES[task]
    user_prompt = data["template"].format(topic=topic, tone=tone, length=length)
    return data["system"], user_prompt


def format_output(task, topic, text):
    """Give output a clean format with heading and line wrapping."""
    title = TEMPLATES[task]["name"]
    lines = []
    lines.append("=" * 50)
    lines.append(title.upper() + "  |  Topic: " + topic)
    lines.append("=" * 50)
    for para in text.strip().split("\n"):
        if para.strip() == "":
            lines.append("")
        else:
            lines.append(textwrap.fill(para, width=70))
    lines.append("=" * 50)
    return "\n".join(lines)


# ---------------- Demo mode ----------------

def demo_generate(task, topic, tone, length, temperature):
    """Sample output when no API key is available. Not real AI."""
    samples = {
        "blog": (
            f"Title: Why {topic} Matters for Students\n\n"
            f"Introduction: Today many students are learning about {topic}. "
            "It is becoming an important skill for the future.\n\n"
            "Main points:\n"
            "1. Start with basics and practice daily.\n"
            "2. Build small projects to learn faster.\n"
            "3. Share your work and take feedback.\n\n"
            "Conclusion: Small daily effort gives big results. "
            "Start today, stay consistent."
        ),
        "email": (
            f"Subject: Regarding {topic}\n\n"
            "Respected Sir/Madam,\n\n"
            f"I am writing this email regarding {topic}. "
            "I request you to please guide me on the next steps. "
            "I will be thankful for your support.\n\n"
            "Thank you.\n"
            "Regards,\nVinit Jadhav"
        ),
        "code": (
            f"Topic: {topic}\n\n"
            "Simple explanation: This concept helps us solve a problem "
            "step by step. First understand the input, then the logic, "
            "then the output.\n\n"
            "Example:\n"
            "  x = 5\n"
            "  print(x * 2)   # output: 10\n\n"
            "Practice tip: Type the code yourself and change values "
            "to see what happens."
        ),
        "social": (
            f"Excited to share my learning journey about {topic}! 🚀\n"
            "Learning step by step, building small things every day. "
            "Consistency is the real secret.\n\n"
            "#Learning #StudentLife #AI #Growth #Consistency"
        ),
    }
    note = (
        f"\n\n[Demo mode | tone={tone} | length={length} words | "
        f"temperature={temperature} | No API key found, "
        "this is sample output]"
    )
    return samples[task] + note


# ---------------- Real API mode (optional) ----------------

def api_generate(system_prompt, user_prompt, temperature):
    """Try OpenAI first, then Gemini. Return None if no key/package."""
    openai_key = os.environ.get("OPENAI_API_KEY")
    gemini_key = os.environ.get("GEMINI_API_KEY")

    if openai_key:
        try:
            from openai import OpenAI

            client = OpenAI(api_key=openai_key)
            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt},
                ],
                temperature=temperature,
            )
            return response.choices[0].message.content
        except Exception as e:
            print("OpenAI error, using demo mode:", e)
            return None

    if gemini_key:
        try:
            import google.generativeai as genai

            genai.configure(api_key=gemini_key)
            model = genai.GenerativeModel("gemini-1.5-flash")
            full_prompt = system_prompt + "\n\n" + user_prompt
            response = model.generate_content(
                full_prompt,
                generation_config={"temperature": temperature},
            )
            return response.text
        except Exception as e:
            print("Gemini error, using demo mode:", e)
            return None

    return None


def generate(task, topic, tone="friendly", length=150, temperature=0.7):
    """Main function: build prompt, call API or demo, format output."""
    if task not in TEMPLATES:
        return "Invalid task. Choose: blog, email, code, social"

    # temperature control: keep between 0.0 and 1.0
    temperature = max(0.0, min(1.0, temperature))

    system_prompt, user_prompt = build_prompt(task, topic, tone, length)

    result = api_generate(system_prompt, user_prompt, temperature)
    if result is None:
        result = demo_generate(task, topic, tone, length, temperature)

    return format_output(task, topic, result)


# ---------------- CLI ----------------

def run_demo():
    print("AI Writing Assistant - Demo Mode")
    print("Running 4 sample tasks...\n")
    print(generate("blog", "Generative AI", tone="friendly", length=150, temperature=0.7))
    print()
    print(generate("email", "internship joining", tone="formal", length=100, temperature=0.3))
    print()
    print(generate("code", "Python loops", tone="simple", length=120, temperature=0.2))
    print()
    print(generate("social", "my first AI internship", tone="excited", length=50, temperature=0.9))


def run_interactive():
    print("AI Writing Assistant")
    print("Tasks: blog, email, code, social")
    task = input("Choose task: ").strip().lower()
    topic = input("Enter topic: ").strip()
    tone = input("Tone (friendly/formal/excited): ").strip() or "friendly"
    length_input = input("Length in words (default 150): ").strip()
    length = int(length_input) if length_input.isdigit() else 150
    temp_input = input("Temperature 0.0-1.0 (default 0.7): ").strip()
    try:
        temperature = float(temp_input) if temp_input else 0.7
    except ValueError:
        temperature = 0.7

    print()
    print(generate(task, topic, tone, length, temperature))


if __name__ == "__main__":
    if "--demo" in sys.argv:
        run_demo()
    else:
        # If no API key and not interactive terminal, run demo
        if not sys.stdin.isatty():
            run_demo()
        else:
            run_interactive()
