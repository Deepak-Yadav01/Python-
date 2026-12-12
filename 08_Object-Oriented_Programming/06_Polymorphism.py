
# Definition: Polymorphism means one interface with different implementations or behaviours.
# Programming mein Polymorphism ka matlab hai: Same method, function ya operator ka different situations mein different behaviour perform karna.
class Dog:
    def sound(self):
        print("Dog barks")

class Cat:
    def sound(self):
        print("Cat meows")

dog = Dog()
cat = Cat()

dog.sound()
cat.sound()

# - Dono classes mein method ka naam sound() same hai.
# - Lekin Dog ka sound alag hai.
# - Cat ka sound alag hai.
# Yahi Polymorphism hai.

# Types of Polymorphism in Python

# Duck Typing
# Method Overriding
# Operator Overloading
# Method Overloading