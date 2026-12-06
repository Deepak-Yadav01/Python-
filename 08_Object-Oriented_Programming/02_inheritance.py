
# Inheritance is an OOP concept in which one class acquires the properties and methods of another class.
# Inheritance की मदद से एक class दूसरी class के properties (variables) और methods (functions) को प्राप्त कर सकती है।

# Parent Class
class Animal:

    def eat(self):
        print("Animal is eating")

    def sleep(self):
        print("Animal is sleeping")


# Child Class
class Dog(Animal):

    def bark(self):
        print("Dog is barking")


# Object
dog1 = Dog()

dog1.eat()
dog1.sleep()
dog1.bark()

# Types of Inheritance in Python

# Single Inheritance
# Multiple Inheritance
# Multilevel Inheritance
# Hierarchical Inheritance
# # Hybrid Inheritance


# multiple inheritance
class Father:

    def skills1(self):
        print("Father: Driving")


class Mother:

    def skills2(self):
        print("Mother: Cooking")


class Child(Father, Mother):

    def skills3(self):
        print("Child: Programming")


obj = Child()

obj.skills1()
obj.skills2()
obj.skills3()


# Multilevel Inheritance
class Grandfather:

    def property(self):
        print("Grandfather has land")


class Father(Grandfather):

    def car(self):
        print("Father has a car")


class Son(Father):

    def bike(self):
        print("Son has a bike")


obj = Son()

obj.property()
obj.car()
obj.bike()


# Hierarchical Inheritance
# जब एक Parent class को दो या दो से अधिक Child classes inherit करती हैं, तो उसे Hierarchical Inheritance कहते हैं।
class Father:

    def property(self):
        print("Father has property")


class Son(Father):

    def bike(self):
        print("Son has a bike")


class Daughter(Father):

    def car(self):
        print("Daughter has a car")


obj1 = Son()
obj2 = Daughter()

obj1.property()
obj1.bike()

obj2.property()
obj2.car()