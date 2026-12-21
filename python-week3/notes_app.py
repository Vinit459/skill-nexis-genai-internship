# Mini Project - Notes App (file based)
# Note add karo, saare notes dekho, word search karo
# Saare notes notes.txt file me save hote hain

NOTES_FILE = "notes.txt"


def add_note(text):
    with open(NOTES_FILE, "a") as f:
        f.write(text + "\n")
    print("Note save ho gaya:", text)


def show_notes():
    try:
        with open(NOTES_FILE, "r") as f:
            lines = f.readlines()
    except FileNotFoundError:
        print("Abhi koi note nahi hai")
        return

    if not lines:
        print("Abhi koi note nahi hai")
        return

    print("Mere notes:")
    for i, line in enumerate(lines, start=1):
        print(i, "-", line.strip())


def search_notes(word):
    try:
        with open(NOTES_FILE, "r") as f:
            lines = f.readlines()
    except FileNotFoundError:
        print("Abhi koi note nahi hai")
        return

    print("Search:", word)
    found = False
    for line in lines:
        if word.lower() in line.lower():
            print("-", line.strip())
            found = True
    if not found:
        print("Kuch nahi mila")


# Demo - bina input ke chalega, sample notes ke saath
if __name__ == "__main__":
    # purani demo file saaf karke fresh start
    open(NOTES_FILE, "w").close()

    add_note("Python me file open karne ke liye with open use karte hain")
    add_note("Module matlab ready-made code, import karke use karo")
    add_note("College kal 10 baje hai")
    add_note("LeetCode daily practice karna hai")

    print()
    show_notes()

    print()
    search_notes("python")
    search_notes("cricket")
