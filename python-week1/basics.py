# Week 1 practice - Vinit Jadhav
name = "Vinit"
age = 19
print("My name is", name, "and I am", age, "years old")

a = 10
b = 3
print("Add:", a+b, "Subtract:", a-b, "Multiply:", a*b, "Divide:", a/b)

marks = 78
if marks >= 40:
    print("Pass")
else:
    print("Fail")

for i in range(1, 6):
    print("Number:", i)

fruits = ["apple", "banana", "mango"]
print(fruits)
print(fruits[0])

student = {"name": "Vinit", "course": "Python", "marks": 78}
print(student["name"], student["marks"])

def square(n):
    return n * n
print("Square of 7:", square(7))

text = "python is easy"
print(text.upper())
print(len(text))
