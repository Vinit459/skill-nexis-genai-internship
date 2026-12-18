# Week 1 Assignment — Tokenizer Comparison

**Name:** Vinit Jadhav
**Internship:** Skill Nexis — Generative AI & LLMs
**Week:** 1 (GenAI Foundations & Prompt Engineering)

## What is a tokenizer?

Before an LLM reads text, the text is broken into small pieces.
These pieces are called **tokens**. A token can be a full word,
a part of a word, or even one character.

Example: "learning" can become `learn` + `ing`.

Tokenization is important because the model does not read letters
directly. It reads tokens. Good tokenization means less unknown
words and better understanding.

In this task I compared three popular methods on the same sentences:
**BPE, WordPiece and SentencePiece.**

> Note: My Python demo (`tokenizer_demo.py`) is a simple demo made
> with basic Python logic to understand the idea. These are not real
> trained tokenizers. Real tokenizers are trained on very big data.

## 1. BPE (Byte Pair Encoding)

Simple words mein: BPE baar-baar sabse zyada aane wale character
pairs ko jodta hai. Pehle characters, phir chhote pieces, phir
bade pieces bante hain.

- Used in: GPT models
- Continuation pieces par koi special mark nahi hota
- Example: `unbelievable` → `un`, `believ`, `able`

**Pros:** Simple idea, unknown words ko pieces mein tod deta hai.
**Cons:** Sirf frequency dekhta hai, meaning nahi samajhta.

## 2. WordPiece

WordPiece bhi subword pieces banata hai, lekin ye dekhta hai ki
kaunsa piece model ke liye sabse useful hoga, sirf frequent wala nahi.

- Used in: BERT
- Word ke beech wale pieces `##` se shuru hote hain
- Example: `unbelievable` → `un`, `##believ`, `##able`

`##` dekhkar pata chal jata hai ki ye piece word ke beech ka hai,
naya word nahi hai.

**Pros:** `##` mark se word boundary clear rehti hai.
**Cons:** Training thoda zyada complex hai BPE se.

## 3. SentencePiece

SentencePiece poori sentence ko ek stream ki tarah dekhta hai.
Space ko bhi ek symbol `▁` se dikhata hai. Isliye ye un languages
ke liye bhi achha hai jahan spaces nahi hote, jaise Chinese ya Japanese.

- Used in: T5, LLaMA type models
- Space = `▁` mark
- Example: `unbelievable technology` → `▁un`, `believ`, `able`, `▁techno`, `logy`

**Pros:** Language independent hai, space wali problem nahi hai.
**Cons:** `▁` wala style pehle thoda confusing lagta hai.

## Comparison on same corpus

Maine teeno ko same 4 sentences par chalaya. Output ye aaya:

| Sentence | BPE | WordPiece | SentencePiece |
|---|---|---|---|
| I am learning Python | i, am, learn, ing, python | i, am, learn, ##ing, python | ▁i, ▁am, ▁learn, ing, ▁python |
| Generative AI is interesting | gener, ative, ai, is, interest, ing | gener, ##ative, ai, is, interest, ##ing | ▁gener, ative, ▁ai, ▁is, ▁interest, ing |
| unbelievable technology | un, believ, able, techno, logy | un, ##believ, ##able, techno, ##logy | ▁un, believ, able, ▁techno, logy |
| tokenization is important | token, ization, is, important | token, ##ization, is, important | ▁token, ization, ▁is, ▁important |

## Main differences

| Point | BPE | WordPiece | SentencePiece |
|---|---|---|---|
| Basic idea | Frequent pairs ko merge karo | Useful pieces choose karo | Poori sentence ek stream |
| Special mark | Koi nahi | `##` beech wale piece par | `▁` space ke liye |
| Famous model | GPT | BERT | T5, LLaMA |
| Space handling | Pehle words alag karte hain | Pehle words alag karte hain | Space bhi token ka part hai |
| Best for | English type text | Understanding tasks (BERT) | Many languages |

## Conclusion

Teeno ka kaam ek hi hai — bade words ko chhote known pieces mein
todna, taaki model unknown word par atke nahi. Farak sirf style ka hai:

- BPE sabse simple hai.
- WordPiece `##` se clear batata hai ki piece word ke beech ka hai.
- SentencePiece space ko bhi sambhalta hai, isliye multi-language
  ke liye best hai.

Maine ye seekha ki LLM text ko word-by-word nahi, token-by-token
padhta hai. Isi liye prompt ki length tokens mein count hoti hai,
words mein nahi.

## Code

Demo code is in `tokenizer_demo.py`. Run it with:

```
python tokenizer_demo.py
```
