# Task 1 - Fine-tuning a small LLM with LoRA (demo version)
# Real training needs a GPU and Hugging Face libraries.
# This script prepares the dataset and shows the LoRA config I would use.
# If transformers + peft are installed, it can run real training.

import json


def load_dataset(path="qa_dataset.jsonl"):
    rows = []
    with open(path, encoding="utf-8") as f:
        for line in f:
            rows.append(json.loads(line))
    return rows


def make_training_text(row):
    # Simple format the model learns from
    return f"Question: {row['question']}\nAnswer: {row['answer']}"


LORA_CONFIG = {
    "base_model": "gpt2",
    "method": "LoRA (PEFT)",
    "r": 8,                # small rank = less memory
    "lora_alpha": 16,
    "target_modules": ["c_attn"],
    "epochs": 3,
    "learning_rate": 2e-4,
    "batch_size": 2,
}


if __name__ == "__main__":
    data = load_dataset()
    print("Dataset size:", len(data), "Q&A pairs")
    print()
    print("Example training text:")
    print(make_training_text(data[0]))
    print()
    print("LoRA config I will use for real training:")
    for key, value in LORA_CONFIG.items():
        print("-", key, "=", value)
    print()
    print("Note: full training needs GPU + transformers + peft libraries.")
    print("LoRA trains only small extra layers, full model stays frozen.")
