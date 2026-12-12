# Definition: Encapsulation is the process of wrapping data (variables) and methods (functions) into a single unit called a class and restricting direct access to some of the object's data.

class Student:

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)


student1 = Student("Deepak", 25)

student1.display()

# Access Modifiers in Python
# Access Modifier	Syntax	Meaning

# Public	     name	    कहीं से भी access कर सकते हैं
# Protected     _name	    Internal/subclass use के लिए intended
# Private	   __name	    Direct access को restrict करता है


# A. Public Members
# Public members को class के अंदर और बाहर दोनों जगह access कर सकते हैं।
class Student:

    def __init__(self, name):
        self.name = name

student1 = Student("Deepak")

print(student1.name)


# B. Protected Members
# Protected members के नाम के आगे single underscore _ लगाया जाता है।
class Student:

    def __init__(self, name, age):
        self.name = name
        self._age = age


student1 = Student("Deepak", 25)

print(student1.name)
print(student1._age)


# C. Private Members
# Private members के नाम के आगे double underscore __ लगाया जाता है।

# इन्हें class के बाहर सीधे उसी नाम से access नहीं कर सकते।

class Student:

    def __init__(self, name, age):
        self.name = name
        self.__age = age


student1 = Student("Deepak", 25)

print(student1.name)

print(student1.__age)  # Error