# Encapsulation में Getter और Setter बहुत महत्वपूर्ण हैं।

# इनका उपयोग private variables को controlled तरीके से access और modify करने के लिए किया जाता है।
# - Getter: Private variable की value प्राप्त करना।
# - Setter: Private variable की value update करना।

class Student:

    def __init__(self, name, age):
        self.name = name
        self.__age = age

    # Getter
    def get_age(self):
        return self.__age

    # Setter
    def set_age(self, age):

        if age > 0:
            self.__age = age

        else:
            print("Invalid Age!")


student1 = Student("Deepak", 25)

# Get value
print(student1.get_age())

# Update value
student1.set_age(26)

print(student1.get_age())

# Invalid update
student1.set_age(-5)



# Encapsulation Using @property Decorator
# Python में Getter और Setter बनाने का एक बेहतर तरीका @property decorator है।
class Student:

    def __init__(self, age):
        self.__age = age

    @property
    def age(self):
        return self.__age

    @age.setter
    def age(self, value):

        if value > 0:
            self.__age = value

        else:
            print("Age must be positive!")


student1 = Student(25)

# Getter
print(student1.age)

# Setter
student1.age = 26

print(student1.age)

# Invalid value
student1.age = -10