
# Python में OOP (Object-Oriented Programming) एक programming approach है, जिसमें हम code को Classes और Objects के माध्यम से organize करते हैं।

# OOP का मुख्य उद्देश्य है:
# - Code Reusability (एक code को बार-बार इस्तेमाल करना)
# - Code Organization (Code को व्यवस्थित रखना)
# - Data Security (Data को सुरक्षित रखना)
# - Easy Maintenance (Code को आसानी से manage करना)

# 1. What is Class?
# Definition: A class is a blueprint or template for creating objects.
class Student:

    name = "Deepak"
    age = 25
    course = "B.Tech"
    marks = 85


print(Student.name)
print(Student.age)
print(Student.course)
print(Student.marks)
# yha Student ek class h.
print("--------------------------------------------------------------------------")

# OBJECT?
# Definition: An object is an instance of a class.


class Student:
    def __init__(self, name, age, course):  
        self.name = name
        self.age = age
        self.course = course


student1 = Student("Jyoti", 26, "B-Tech")
student2 = Student("Deepak", 25, "B-Tech")
student3 = Student("Mahi", 28, "BCA")


print(student1.name, student1.age, student1.course)
print(student2.name, student2.age, student2.course)
print(student3.name, student3.age, student3.course)


# ___init__()   ko Constructor ya Initializer Method,,,,जब हम कोई नया Object बनाते हैं, तब Python automatically __init__() को call करता है।
# __init__() को manually call नहीं किया। Object बनाते ही यह execute हो गया।

# Definition: self represents the current instance of the class.



# Multiple Objects from Single Class

class Employee:

    def __init__(self, name, department, salary):

        self.name = name
        self.department = department
        self.salary = salary

    def display(self):

        print("Employee Name:", self.name)
        print("Department:", self.department)
        print("Salary:", self.salary)


emp1 = Employee("Deepak", "Store", 25000)
emp2 = Employee("Rahul", "IT", 30000)
emp3 = Employee("Aman", "HR", 28000)


emp1.display()

print("----------------")

emp2.display()

print("----------------")

emp3.display()