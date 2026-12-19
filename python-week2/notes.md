# Week 2 Notes - OOP in Python

## Class and Object
- Class ek blueprint hota hai, jaise Student ka design.
- Object us blueprint se bani asli cheez hai, jaise s1 = Student("Vinit", 85).

## Constructor (__init__)
- Jab object banta hai, __init__ apne aap chal jata hai.
- Isme hum object ki starting values set karte hain, jaise name aur marks.

## self
- self matlab "ye wala object khud".
- self.name matlab is student ka naam.

## Methods
- Class ke andar wale functions ko methods kehte hain.
- Jaise show(), deposit(), withdraw().

## Inheritance
- Ek class dusri class ki cheezein le sakti hai.
- Teacher, Person se inherit karta hai, to name wala kaam dobara nahi likhna padta.
- super().__init__() se parent class ka constructor chalate hain.

## Maine kya banaya
1. Student class - marks se Pass/Fail
2. BankAccount class - deposit aur withdraw, balance check ke saath
3. Teacher class - inheritance ka example
4. Library Management mini project - book add, issue, return
