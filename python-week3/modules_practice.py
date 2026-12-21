# Week 3 - Modules practice
# Module matlab ready-made code jo hum import karke use karte hain

import math
import random
import datetime
import os

# math module
print("Square root of 49:", math.sqrt(49))
print("Pi ki value:", math.pi)
print("2 ki power 10:", math.pow(2, 10))

# random module
print("Random number 1-100:", random.randint(1, 100))
fruits = ["apple", "banana", "mango", "orange"]
print("Random fruit:", random.choice(fruits))

# datetime module
today = datetime.date.today()
print("Aaj ki date:", today)
now = datetime.datetime.now()
print("Abhi ka time:", now.strftime("%H:%M:%S"))

# os module
print("Current folder:", os.getcwd())
print("student.txt hai kya?", os.path.exists("student.txt"))

# Apna khud ka module import karna
import mytools

print("mytools.square(7):", mytools.square(7))
print("mytools.is_even(10):", mytools.is_even(10))
print("mytools.is_even(7):", mytools.is_even(7))
print(mytools.greet("Vinit"))
