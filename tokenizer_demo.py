"""
Week 1 - Tokenizer comparison demo
Vinit Jadhav, Skill Nexis Generative AI & LLMs Internship

Note: This is a SIMPLE DEMO made with basic Python logic to understand
how BPE, WordPiece and SentencePiece split words differently.
These are not real trained tokenizers. Real tokenizers are trained
on big data. Here I used small rules so I can see the idea clearly.
"""

# Same corpus for all three
corpus = [
    "I am learning Python",
    "Generative AI is interesting",
    "unbelievable technology",
    "tokenization is important",
]

# A small list of common pieces, like a tiny vocabulary
# In real BPE, these pieces come from merging frequent pairs again and again.
bpe_pieces = ["un", "believ", "able", "token", "ization", "learn", "ing",
              "gener", "ative", "techno", "logy", "python", "interest", "am", "is", "ai", "important"]

wordpiece_pieces = ["un", "believ", "able", "token", "ization", "learn", "ing",
                    "gener", "ative", "techno", "logy", "python", "interest", "am", "is", "ai", "important"]


def split_with_pieces(word, pieces, prefix=""):
    """Greedy split: take the longest known piece from the start."""
    word = word.lower()
    result = []
    i = 0
    first = True
    while i < len(word):
        found = None
        for piece in sorted(pieces, key=len, reverse=True):
            if word.startswith(piece, i):
                found = piece
                break
        if found is None:
            # unknown part, take one character
            found = word[i]
        if first:
            result.append(found)
            first = False
        else:
            result.append(prefix + found)
        i += len(found)
    return result


def bpe_tokenize(sentence):
    # BPE style: no special mark for continuation pieces
    tokens = []
    for word in sentence.split():
        tokens.extend(split_with_pieces(word, bpe_pieces, prefix=""))
    return tokens


def wordpiece_tokenize(sentence):
    # WordPiece style: continuation pieces start with ##
    tokens = []
    for word in sentence.split():
        tokens.extend(split_with_pieces(word, wordpiece_pieces, prefix="##"))
    return tokens


def sentencepiece_tokenize(sentence):
    # SentencePiece style: space is shown as _ (underscore-like mark)
    # It treats the full sentence as one stream, spaces are also tokens.
    # Here I use the character "▁" to show space, like real SentencePiece.
    marked = "▁" + sentence.lower().replace(" ", "▁")
    tokens = []
    for part in marked.split("▁"):
        if part == "":
            continue
        pieces = split_with_pieces(part, bpe_pieces, prefix="")
        pieces[0] = "▁" + pieces[0]
        tokens.extend(pieces)
    return tokens


if __name__ == "__main__":
    for sentence in corpus:
        print("Sentence:", sentence)
        print("  BPE          :", bpe_tokenize(sentence))
        print("  WordPiece    :", wordpiece_tokenize(sentence))
        print("  SentencePiece:", sentencepiece_tokenize(sentence))
        print()
