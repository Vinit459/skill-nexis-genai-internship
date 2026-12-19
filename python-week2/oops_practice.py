# Week 2 practice - OOP in Python
# Class, object, constructor, methods, inheritance


class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def result(self):
        if self.marks >= 40:
            return "Pass"
        return "Fail"

    def show(self):
        print(self.name, "-", self.marks, "marks -", self.result())


class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance = self.balance + amount
        print(amount, "deposited. Balance:", self.balance)

    def withdraw(self, amount):
        if amount > self.balance:
            print("Not enough balance")
        else:
            self.balance = self.balance - amount
            print(amount, "withdrawn. Balance:", self.balance)


# Inheritance example
class Person:
    def __init__(self, name):
        self.name = name

    def intro(self):
        print("Hi, I am", self.name)


class Teacher(Person):
    def __init__(self, name, subject):
        super().__init__(name)
        self.subject = subject

    def intro(self):
        print("Hi, I am", self.name, "and I teach", self.subject)


if __name__ == "__main__":
    s1 = Student("Vinit", 85)
    s2 = Student("Rahul", 35)
    s1.show()
    s2.show()

    acc = BankAccount("Vinit", 1000)
    acc.deposit(500)
    acc.withdraw(300)
    acc.withdraw(5000)

    t = Teacher("Sharma Sir", "Python")
    t.intro()
