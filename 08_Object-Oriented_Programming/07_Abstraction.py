
# Definition: Abstraction is the process of hiding internal implementation details and showing only essential features to the user.

# Python में Abstraction implement करने के लिए हम ABC (Abstract Base Class) module का इस्तेमाल करते हैं।

# सबसे पहले module import करते हैं:
from abc import ABC, abstractmethod

# इसमें मुख्य रूप से तीन चीजें होती हैं:
# 1. ABC
# 2. abstractmethod
# 3. Abstract Class

# What is an Abstract Class?
# Ans: A class containing at least one abstract method is called an Abstract Class.


# B. Abstract Method
# ऐसा method जिसके अंदर केवल declaration होती है, implementation child class में दी जाती है।

# इसे @abstractmethod decorator से define करते हैं।

from abc import ABC, abstractmethod

class Animal(ABC):

    @abstractmethod
    def sound(self):
        pass


class Dog(Animal):

    def sound(self):
        print("Dog barks")


class Cat(Animal):

    def sound(self):
        print("Cat meows")


dog = Dog()
cat = Cat()

dog.sound()
cat.sound()


# Important Point: Abstract Class का Object क्यों नहीं बनता?
from abc import ABC, abstractmethod

class Student(ABC):

    @abstractmethod
    def display(self):
        pass


s1 = Student()
# TypeError: Can't instantiate abstract class Student
# ऐसा इसलिए होता है क्योंकि Student एक Abstract Class है और उसका abstract method अभी implement नहीं हुआ है।

