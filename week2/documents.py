"""
Sample documents for Week 2 RAG practice.
54 short documents on AI, ML, Python and related topics.
In a real project these would come from PDFs, notes or a website.
"""

_RAW = [
    ("What is Generative AI", "Generative AI creates new content like text, images and code by learning patterns from large amounts of training data."),
    ("What is a Large Language Model", "A large language model or LLM is trained on huge text data to predict the next token. GPT, Claude and Gemini are examples of LLMs."),
    ("Tokenization basics", "Tokenization splits text into small pieces called tokens. Models read and generate tokens, not full words or characters."),
    ("BPE tokenizer", "Byte Pair Encoding or BPE merges the most frequent pairs of characters step by step to build a vocabulary of subword tokens."),
    ("WordPiece tokenizer", "WordPiece is used by BERT. It marks continuation pieces with ## so the model knows a token is part of a bigger word."),
    ("SentencePiece tokenizer", "SentencePiece treats text as a raw stream and uses a special symbol for spaces, so it works well for many languages."),
    ("Embeddings explained", "Embeddings convert words or documents into lists of numbers called vectors. Similar meaning gives vectors that are close to each other."),
    ("Transformer architecture", "The transformer uses self-attention so every token can look at other tokens in the sentence. It is the base of modern LLMs."),
    ("Self-attention", "Self-attention gives importance weights to different words in a sentence, for example connecting the word it with the noun it refers to."),
    ("Prompt engineering", "Prompt engineering means writing clear instructions for an LLM with role, context, examples and output format to get better answers."),
    ("Zero-shot prompting", "Zero-shot prompting asks the model to do a task without giving any example. It works for simple and common tasks."),
    ("Few-shot prompting", "Few-shot prompting gives a few input-output examples in the prompt so the model copies the same pattern for the new input."),
    ("Chain of thought", "Chain-of-thought prompting asks the model to solve a problem step by step, which improves answers in maths and logic questions."),
    ("System prompts", "A system prompt sets the role and rules for the AI assistant, like tone, language and what it should or should not do."),
    ("Temperature in LLMs", "Temperature controls randomness. Low temperature gives safe and fixed answers, high temperature gives more creative but risky answers."),
    ("What is RAG", "Retrieval Augmented Generation or RAG first searches relevant documents and then gives them to the LLM to answer from those documents."),
    ("Why RAG is useful", "RAG reduces hallucination because the model answers from real documents and can show sources. It also works with private or latest data."),
    ("Vector databases", "A vector database stores embeddings and finds the nearest vectors fast. ChromaDB, Pinecone, FAISS and Weaviate are popular options."),
    ("ChromaDB basics", "ChromaDB is an open-source vector database that runs locally in Python. We add documents with ids and query them with text or embeddings."),
    ("Pinecone basics", "Pinecone is a managed cloud vector database. It needs an API key and is good when many users search the same index online."),
    ("Chunking documents", "Chunking splits long documents into small pieces before indexing. Small chunks make search results more focused and accurate."),
    ("Semantic search", "Semantic search finds documents by meaning using embeddings, not only exact keyword matching like normal search."),
    ("LangChain introduction", "LangChain is a framework to build LLM apps. It gives chains, prompts, memory, tools, agents and document loaders in one place."),
    ("LangChain chains", "A chain connects steps like prompt, model and output parser in a fixed order. LCEL uses the pipe symbol to join these steps."),
    ("LangChain agents", "An agent uses an LLM to decide which tool to call, observes the result, and repeats until it can give the final answer."),
    ("Tools for agents", "Tools give agents extra powers like web search, calculator, database query or running code. Each tool needs a name and description."),
    ("Buffer memory", "Buffer memory stores the full chat history and sends all of it to the model. It is simple but becomes long and costly in big chats."),
    ("Window memory", "Window memory keeps only the last few messages of the conversation. Old messages are removed, so context stays short."),
    ("Summary memory", "Summary memory compresses old conversation into a short summary. It saves tokens but may lose small details."),
    ("Hallucination in AI", "Hallucination is when an AI model gives a wrong answer with full confidence. Grounding answers in documents helps reduce it."),
    ("Fine-tuning vs RAG", "Fine-tuning changes model weights for a style or task. RAG keeps the model same and adds external knowledge at question time."),
    ("Python variables", "A variable stores a value with a name, like name equals Vinit. Python decides the data type automatically from the value."),
    ("Python lists", "A list stores many values in order using square brackets. Lists are changeable and can hold mixed data types."),
    ("Python dictionaries", "A dictionary stores key-value pairs using curly brackets. It is useful for data like student name, age and city together."),
    ("Python functions", "A function is a reusable block of code made with the def keyword. It can take inputs called parameters and return a result."),
    ("Python loops", "For loops repeat work for every item in a sequence. While loops repeat until a condition becomes false."),
    ("Python if else", "If-else statements take decisions in code. The if block runs when the condition is true, otherwise the else block runs."),
    ("Machine learning basics", "Machine learning teaches computers to learn patterns from data instead of writing rules for every case by hand."),
    ("Supervised learning", "In supervised learning the training data has correct answers called labels, like spam or not spam for emails."),
    ("Unsupervised learning", "Unsupervised learning finds groups or patterns in data without labels. Clustering customers into groups is one example."),
    ("Overfitting", "Overfitting happens when a model memorizes training data but fails on new data. More data and simple models help avoid it."),
    ("Train test split", "We split data into training and testing parts. The test part checks how the model performs on unseen data."),
    ("Neural networks", "A neural network has layers of small units called neurons. Each layer learns features from the previous layer output."),
    ("API basics", "An API lets two software programs talk to each other. The OpenAI and Gemini APIs let Python apps use LLM models."),
    ("API keys safety", "API keys are like passwords. Keep them in environment variables and never upload them to public GitHub repositories."),
    ("Git and GitHub", "Git tracks code changes on your computer. GitHub stores repositories online so others can see and review your work."),
    ("Virtual environments", "A virtual environment keeps project packages separate, so one project library version does not break another project."),
    ("pip package manager", "pip installs Python packages from PyPI. For example pip install langchain chromadb installs both libraries."),
    ("JSON format", "JSON stores data as key-value pairs in text form. APIs mostly send and receive data in JSON format."),
    ("Web search tool", "A web search tool lets an agent find latest information from the internet, which the LLM alone may not know."),
    ("Calculator tool", "A calculator tool does exact maths for the agent, because LLMs can make small mistakes in arithmetic calculations."),
    ("Document retrieval tool", "A document retrieval tool searches our own document collection and returns the most relevant pieces with their sources."),
    ("Source citations", "Citations show which document an answer came from. This builds trust and helps users verify the information themselves."),
    ("Voice assistants", "A voice assistant listens to speech, converts it to text, understands the request and replies in voice, like Voice Mitra in Hindi and Marathi."),
]


def get_sample_documents():
    """Return documents as dicts with id, title, source and text."""
    documents = []
    for i, (title, text) in enumerate(_RAW, start=1):
        documents.append({
            "id": f"doc-{i:02d}",
            "title": title,
            "source": "sample_documents",
            "text": text,
        })
    return documents


if __name__ == "__main__":
    docs = get_sample_documents()
    print(f"Total sample documents: {len(docs)}")
    print("First document:", docs[0]["title"])
