# Week 3 - File Handling practice
# File me likhna, padhna, append karna seekha

# 1. File me likhna ("w" mode - purana data saaf ho jata hai)
with open("student.txt", "w") as f:
    f.write("Name: Vinit\n")
    f.write("Course: Python Programming\n")
    f.write("Week: 3\n")

print("File likh di: student.txt")

# 2. File padhna ("r" mode)
with open("student.txt", "r") as f:
    content = f.read()
print("File ka content:")
print(content)

# 3. Append karna ("a" mode - purana data rehta hai, naya jud jata hai)
with open("student.txt", "a") as f:
    f.write("Topic: File Handling\n")

print("Ek line append kar di")

# 4. Line by line padhna
print("Line by line:")
with open("student.txt", "r") as f:
    for line in f:
        print("-", line.strip())

# 5. File na mile to error handle karna
try:
    with open("ye_file_nahi_hai.txt", "r") as f:
        print(f.read())
except FileNotFoundError:
    print("File nahi mili, koi baat nahi - program crash nahi hua")
