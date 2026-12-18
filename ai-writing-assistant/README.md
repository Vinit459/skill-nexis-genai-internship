# AI Writing Assistant

**Week 1 Mini Project — Skill Nexis Generative AI & LLMs Internship**
**By:** Vinit Jadhav

## What is this project?

This is a small Python app that helps in writing tasks using
prompt templates. It has 4 tasks:

1. **Blog writing** — title, introduction, main points, conclusion
2. **Email drafting** — subject, greeting, message, closing
3. **Code explanation** — simple explanation for beginners
4. **Social media post** — short catchy post with hashtags

## Features

- Prompt templates for all 4 tasks (system prompt + user prompt)
- Tone control (friendly, formal, excited, simple)
- Length control (words)
- Temperature control (0.0 = fixed/safe answer, 1.0 = more creative)
- Clean output formatting with heading and wrapped lines
- Works with OpenAI API or Gemini API if API key is available
- Demo mode: runs without any API key and shows sample output

## How to run

Demo mode (no API key needed):

```
python main.py --demo
```

Interactive mode:

```
python main.py
```

Then choose task, topic, tone, length and temperature.

## Using real API (optional)

Set your API key in environment variable, do not write key in code.

Windows (PowerShell):
```
$env:OPENAI_API_KEY="your-key-here"
python main.py
```

Or for Gemini:
```
$env:GEMINI_API_KEY="your-key-here"
python main.py
```

If API key is not set, app automatically runs in demo mode.
Demo output is sample output, not real AI output.

## Example input

```
Choose task: blog
Enter topic: Generative AI
Tone: friendly
Length in words: 150
Temperature: 0.7
```

## Example output (demo mode)

```
==================================================
BLOG WRITING  |  Topic: Generative AI
==================================================
Title: Why Generative AI Matters for Students

Introduction: Today many students are learning about
Generative AI. It is becoming an important skill for
the future.
...
==================================================
```

## What I learned

- Prompt template matlab ready-made format, sirf topic badalna padta hai.
- System prompt AI ko role deta hai, jaise teacher ya writer.
- Temperature se answer creative ya fixed hota hai.
- API key code mein nahi likhni chahiye, environment variable mein
  rakhni chahiye.
