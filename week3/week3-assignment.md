# Week 3 Assignment - Fine-Tuning & Multi-Modal AI

By Vinit Jadhav, Skill Nexis Generative AI & LLMs Internship.

## 1. Fine-tuning with LoRA
I prepared a small Q&A dataset (`qa_dataset.jsonl`, 8 pairs) and a
training script (`finetune_demo.py`) with LoRA config for GPT-2:
rank 8, alpha 16, 3 epochs. LoRA trains only small extra layers,
the full model stays frozen, so it needs much less memory than full
fine-tuning. Real training needs a GPU with transformers + peft,
so this is the honest demo version: dataset + config + format ready.

## 2. Image captioning pipeline
`image_captioning.py` follows the pipeline: image -> vision-language
model (BLIP) -> text caption. In demo mode, without downloading the
big model, it makes a simple caption from file information.

## 3. Multi-agent system
`multi_agent.py` has three agents: Searcher collects facts,
Summariser makes a short summary, Writer writes the report.
This is the same idea as CrewAI/AutoGen, written in simple Python
so every step is clear.

## 4. Function calling
The agent chooses a tool by name and argument, like
`search_web("RAG")` or `calculator("45*12+30")`, and the program
runs that function. In the mini project, `get_weather("Nanded")`
calls a real external weather API with a demo fallback.

## Mini Project
AI Research Assistant in `mini-project/` - three agents plus
function calling to an external API, output is a structured report.
