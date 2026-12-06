# Python में जब हम Parent और Child class दोनों में constructor बनाते हैं, तो Child class का constructor Parent class के constructor को automatically call नहीं करता।

class Parent:

    def __init__(self):
        print("Parent Constructor")


class Child(Parent):

    def __init__(self):
        print("Child Constructor")


obj = Child()  #यहाँ केवल Child का constructor execute हुआ।


# With super()
# super() का इस्तेमाल Parent class के methods को Child class के अंदर access करने के लिए किया जाता है।

class Parent:

    def __init__(self):
        print("Parent Constructor")


class Child(Parent):

    def __init__(self):
        super().__init__()
        print("Child Constructor")


obj = Child()

# super().__init__()

# Passing Arguments Using super()
class Student:

    def __init__(self, name, age):
        self.name = name
        self.age = age


class College(Student):

    def __init__(self, name, age, course):
        super().__init__(name, age)
        self.course = course


obj = College("Deepak", 25, "B.Tech")

print(obj.name)
print(obj.age)
print(obj.course)



# Method Overriding in Inheritance
# जब Child class में Parent class के same name का method बनाया जाता है, तो Child class का method Parent class के method को override कर देता है।
class Animal:

    def sound(self):
        print("Animal makes sound")


class Dog(Animal):

    def sound(self):
        super().sound()
        print("Dog barks")


obj = Dog()
obj.sound()
