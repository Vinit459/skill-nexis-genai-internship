# Week 3 Notes - File Handling & Modules

## File Handling
- File kholne ke liye `open()` use karte hain.
- "w" mode matlab write - purana data saaf ho jata hai, naya likha jata hai.
- "r" mode matlab read - file padhne ke liye.
- "a" mode matlab append - purana data rehta hai, naya neeche jud jata hai.
- `with open(...) as f:` use karna best hai, kaam hone par file apne aap band ho jati hai.
- Line by line padhna ho to `for line in f:` chalao.
- File na mile to FileNotFoundError aata hai, use try-except se handle karte hain taaki program crash na ho.

## Modules
- Module matlab ready-made code jo kisi ne pehle se bana rakha hai.
- `import math` likhne se math ke functions mil jate hain, jaise math.sqrt().
- random module se random number milta hai - random.randint(1, 100).
- datetime se aaj ki date aur time milta hai.
- os module se folder aur file ki jaankari milti hai, jaise os.path.exists().
- Apna module bhi bana sakte hain - ek .py file banao (mytools.py), phir dusri file me `import mytools` karke uske functions use karo.

## Maine kya banaya
1. file_handling.py - file likhna, padhna, append, line by line, error handle
2. modules_practice.py - math, random, datetime, os ke examples
3. mytools.py - mera khud ka module (square, is_even, greet)
4. Notes App mini project - note add, view, search, sab notes.txt me save
