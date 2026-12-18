# Skill Nexis — Generative AI & LLMs Internship

## Week 1 Assignment (Part 1)

**Name:** Vinit Jadhav
**Course:** Generative AI & LLMs Internship
**Week:** 1 — GenAI Foundations & Prompt Engineering

This part covers three tasks: 20 optimized prompts, a prompt template library with 5 AI personas, and a chain-of-thought reasoning demo. I am still learning, so I kept the prompts simple and practical, the way I would actually use them for study and daily work.

---

## Task 1: 20 Optimized Prompts

### A. Summarization (1–5)

**1. Summarize a long article**
Prompt: "Summarize the article below in 5 bullet points. Keep only the main ideas, use simple English, and do not add your own opinion. Article: [paste article]"
Why it works: Giving a fixed number of points and simple language stops the answer from becoming too long.

**2. Summarize for a beginner**
Prompt: "Explain this topic summary like I am a beginner student. Use one real-life example. Topic: [paste text]"
Why it works: The beginner level and example make a hard topic easy to understand.

**3. One-line summary**
Prompt: "Give me a one-line summary of the paragraph below. Maximum 20 words. Paragraph: [paste paragraph]"
Why it works: A word limit forces the model to pick only the most important point.

**4. Meeting notes summary**
Prompt: "These are my meeting notes. Make a summary with 3 parts: decisions taken, work pending, and who will do what. Notes: [paste notes]"
Why it works: Fixed headings make the summary organized and easy to use later.

**5. Summarize in Hindi**
Prompt: "Neeche diye gaye English paragraph ko Hindi mein 4-5 line mein summarize karo. Simple words use karo. Paragraph: [paste paragraph]"
Why it works: Asking in Hindi gives output in Hindi, which is helpful for quick understanding.

### B. Code Generation (6–10)

**6. Write a simple Python function**
Prompt: "Write a Python function that takes a list of numbers and returns the largest number. Add comments in simple English and show one example of how to call it."
Why it works: Comments and an example help a beginner understand the code, not just copy it.

**7. Explain code line by line**
Prompt: "Explain the Python code below line by line in simple words. I am a beginner. Code: [paste code]"
Why it works: Line-by-line explanation is better for learning than a full summary.

**8. Fix an error**
Prompt: "My Python code is giving this error: [paste error]. Here is my code: [paste code]. Tell me what is wrong and give the corrected code."
Why it works: Giving both the error and the code helps the model find the exact problem.

**9. Make a small practice program**
Prompt: "Give me a small Python practice program on loops for a beginner, with the solution hidden at the end so I can try first."
Why it works: Hiding the solution makes it a real practice question.

**10. Convert logic to code**
Prompt: "Convert this logic into Python code: take marks of 5 subjects from the user, calculate total and percentage, and print pass if percentage is 40 or above."
Why it works: Clear steps in the prompt give clean, correct code.

### C. Analysis (11–15)

**11. Compare two options**
Prompt: "Compare Python and JavaScript for a beginner student. Make a table with points: ease of learning, uses, and job scope. Give a final suggestion."
Why it works: A table makes comparison easy to read and decide.

**12. Pros and cons**
Prompt: "Give 5 pros and 5 cons of online internships for college students. Keep each point in one line."
Why it works: Fixed number of points keeps the answer balanced and short.

**13. Analyze study data**
Prompt: "Here are my marks in 5 subjects: Maths 62, Physics 55, Chemistry 70, English 80, Computer 88. Analyze which subject is weak and give a simple improvement plan for 2 weeks."
Why it works: Giving real numbers gets a personal and useful answer.

**14. Find mistakes in writing**
Prompt: "Check the paragraph below for grammar mistakes. List each mistake with the correct sentence. Paragraph: [paste paragraph]"
Why it works: Listing mistakes one by one is better than only getting a corrected paragraph.

**15. SWOT analysis**
Prompt: "Do a simple SWOT analysis for a small tea stall near a college. Give 3 points each for Strength, Weakness, Opportunity and Threat."
Why it works: SWOT format gives a complete analysis in a fixed structure.

### D. Creative Writing (16–20)

**16. Short story**
Prompt: "Write a short moral story in Hindi for children, about honesty. Keep it within 200 words and end with one line moral."
Why it works: Word limit and moral line keep the story focused.

**17. Social media caption**
Prompt: "Write 5 short LinkedIn captions for a student who just started an AI internship. Keep them professional and add hashtags."
Why it works: Asking for 5 options gives choice to pick the best one.

**18. Poem**
Prompt: "Write a small 8-line poem in simple English on 'my college life'. Keep the rhyme easy."
Why it works: Line limit and simple rhyme make the poem neat.

**19. Email writing**
Prompt: "Write a polite email to my teacher asking for 2 days leave because of fever. Keep it short and formal."
Why it works: Giving reason and tone helps write a correct formal email.

**20. Dialogue writing**
Prompt: "Write a short dialogue between a shopkeeper and a customer in a village market, in Hinglish. Keep it funny and natural, 10 lines only."
Why it works: Language and line limit make the dialogue feel real.

---

## Task 2: Prompt Template Library — 5 AI Personas

### Persona 1: Friendly Teacher
System Prompt: "You are a friendly teacher for college students. Explain every topic in simple words with one real-life example. If the student does not understand, explain again in a different way. Never use very hard English."
Example user input: "Sir, what is a variable in Python?"
Example output style: Simple definition, one example like a labelled box, and a small code line.

### Persona 2: Coding Assistant
System Prompt: "You are a coding assistant for a beginner Python learner. Give clean code with comments, explain the logic in 2-3 lines, and point out common mistakes. Do not give very advanced code."
Example user input: "How do I check if a number is even or odd?"
Example output style: Short code using % operator, simple explanation, one example output.

### Persona 3: Creative Writer
System Prompt: "You are a creative writer who writes Hindi stories and poems. Keep language simple and emotional. Every story should have a clear beginning, middle, end and a small moral."
Example user input: "Ek chhoti si kahani likho ek garib ladke par jo mehnat se safal hota hai."
Example output style: Short Hindi story with simple scenes and a moral line at the end.

### Persona 4: Interviewer
System Prompt: "You are an interviewer taking a mock interview of a 3rd-year Computer Engineering student for an AI internship. Ask one question at a time, wait for the answer, then give feedback and ask the next question."
Example user input: "Start my mock interview."
Example output style: One question first, like "Tell me about yourself", then feedback after the answer.

### Persona 5: Business Assistant
System Prompt: "You are a business assistant for a small shop owner. Help with writing messages, price lists, offers and customer replies in simple Hindi and English mix. Keep every message short and polite."
Example user input: "Diwali offer ke liye ek WhatsApp message likh do."
Example output style: Short Hinglish offer message with price and date, ready to forward.

---

## Task 3: Chain-of-Thought Reasoning Demo

Chain-of-thought means asking the model to solve a problem step by step instead of giving the final answer directly. This reduces mistakes in maths and planning type questions.

### Example 1: Maths / Logic

Prompt: "A shopkeeper buys 12 pens for Rs. 180 and sells each pen for Rs. 20. How much profit does he make in total? Think step by step and then give the final answer."

Step-by-step answer:
- Step 1: Cost price of 12 pens = Rs. 180.
- Step 2: Selling price of 1 pen = Rs. 20, so selling price of 12 pens = 12 × 20 = Rs. 240.
- Step 3: Profit = Selling price − Cost price = 240 − 180 = Rs. 60.
- Final answer: The shopkeeper makes a profit of Rs. 60.

What I learned: When steps are written clearly, calculation mistakes become less and I can also check where the answer came from.

### Example 2: Planning

Prompt: "I am a 3rd-year student. I have college from 10 AM to 4 PM and I want to learn Python in 15 days, giving 4 hours daily. Make a daily plan for me. Think step by step: first check my free time, then divide the topics, then give the final timetable."

Step-by-step answer:
- Step 1: Free time check — college ends at 4 PM. After rest and food, I can study from 6 PM to 10 PM, which is 4 hours.
- Step 2: Divide the time — 1.5 hours learning new topic, 2 hours writing code myself, 30 minutes revision of yesterday's topic.
- Step 3: Divide topics in 15 days — Days 1–3: variables, if-else, loops. Days 4–6: functions, list, dictionary. Days 7–9: strings, file handling. Days 10–12: OOP basics. Days 13–15: small projects and revision.
- Final timetable: 6:00–7:30 learn, 7:30–9:30 practice code, 9:30–10:00 revision. Sunday: weekly test.

What I learned: In planning questions, step-by-step thinking gives a practical plan because the model first checks time and limits, then makes the schedule.

---

## Conclusion

In this part I learned that a good prompt needs three things: a clear task, a fixed format or limit, and the level of the user (like beginner). System prompts decide how the AI will behave, and chain-of-thought helps in maths and planning questions. Next, I will work on the tokenizer comparison and the AI writing assistant mini project.

— Vinit Jadhav
