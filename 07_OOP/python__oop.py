# Python OOP (Object-Oriented Programming)

# **OOP:** Object-Oriented Programming is a programming approach based on classes and objects. It helps organize code, reuse code, and manage complex programs.

# **Why use OOP?
# - Code reusability.
# - Better code organization.
# - Data security.
# - Easy maintenance.
# - Less code duplication.

# ## Class

# A class is a blueprint used to create objects.


# class Student:
#     name = "Ram"

## Object

#  An object is an instance of a class.

# class Student:
#     name = "Ram"

# student = Student()
# print(student.name)

## Constructor (__init__)

#  The `__init__()` method initializes object attributes when an object is created.

class Student:
    def __init__(self, name):
        self.name = name

student = Student("Ram")
print(student.name)
## self
# `self` refers to the current object of a class.
class Student:
    def show(self):
        print("Hello")

student = Student()
student.show()

# Four Pillars of OOP

## Encapsulation

#  Encapsulation means combining data and methods inside a class and controlling access to that data.
# Protects data from direct unwanted changes.

class Bank:
    def __init__(self):
        self.__balance = 5000

    def get_balance(self):
        return self.__balance

bank = Bank()
print(bank.get_balance())
## Inheritance

#  Inheritance allows one class to use the properties and methods of another class.

#  Reuses existing code.
class Animal:
    def eat(self):
        print("Eating")

class Dog(Animal):
    def bark(self):
        print("Barking")

dog = Dog()
dog.eat()
dog.bark()

## Polymorphism

#  Polymorphism means one method or interface can have different behaviors in different classes.

#  Allows the same method name to perform different tasks.


class Dog:
    def sound(self):
        print("Bark")

class Cat:
    def sound(self):
        print("Meow")

for animal in [Dog(), Cat()]:
    animal.sound()


## Abstraction
#  Abstraction means hiding implementation details and showing only essential features.
#  Reduces complexity and hides unnecessary details.
from abc import ABC, abstractmethod

class Vehicle(ABC):
    @abstractmethod
    def start(self):
        pass

class Car(Vehicle):
    def start(self):
        print("Car started")

car = Car()
car.start()


# Types of Methods in Python

## Instance Method

# An instance method works with object data and uses `self`.


class Student:
    def show(self):
        print("Hello Student")

s = Student()
s.show()

## Class Method
# A class method works with class-level data and uses `cls`.

class Student:
    school = "ABC School"

    @classmethod
    def show(cls):
        print(cls.school)

Student.show()

## Static Method
#  A static method belongs to a class but does not require `self` or `cls`.
class Calculator:
    @staticmethod
    def add(a, b):
        return a + b

print(Calculator.add(10, 20))

# Important Special Methods

# **__init__():** Initializes object attributes.

# **__str__():** Returns a readable string representation of an object.

# **__repr__():** Returns an official representation of an object.

# **__len__():** Defines the behavior of `len()`.

# **__del__():** Called when an object is being destroyed.

# Example:
class Student:
    def __init__(self, name):
        self.name = name

    def __str__(self):
        return self.name

student = Student("Ram")
print(student)

# Types of Inheritance

# **Single Inheritance:** One child class inherits from one parent class.

# **Multiple Inheritance:** One child class inherits from multiple parent classes.

# **Multilevel Inheritance:** A class inherits from a child class, creating multiple levels.

# **Hierarchical Inheritance:** Multiple child classes inherit from one parent class.

# **Hybrid Inheritance:** A combination of two or more inheritance types.

# Final Project: Student Management System

from abc import ABC, abstractmethod

class Person(ABC):

    def __init__(self, name, age):
        self.name = name
        self.age = age

    @abstractmethod
    def display(self):
        pass


class Student(Person):

    def __init__(self, name, age, marks):
        super().__init__(name, age)
        self.__marks = marks

    def get_marks(self):
        return self.__marks

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)
        print("Marks:", self.__marks)


class Teacher(Person):

    def display(self):
        print("Teacher:", self.name)
        print("Age:", self.age)


student = Student("Ram", 22, 85)
teacher = Teacher("Hari", 35)

people = [student, teacher]

for person in people:
    person.display()

