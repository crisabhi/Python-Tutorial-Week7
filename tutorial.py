class StringManipulator:
    def __init__(self):
        self.user_string = ""

    def get_String(self):
        self.user_string = input("Enter a string: ")

    def print_String(self):
        print(self.user_string.upper())

class Rectangle:
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def compute_area(self):
        return self.length * self.width

class Person:
    def getGender(self):
        return "Unknown"

class Male(Person):
    def getGender(self):
        return "Male"

class Female(Person):
    def getGender(self):
        return "Female"

class Student:
    def __init__(self, name, roll_number):
        self.name = name
        self.roll_number = roll_number
        self.age = None
        self.marks = None

    def display(self):
        print(f"Name: {self.name}, Roll Number: {self.roll_number}, Age: {self.age}, Marks: {self.marks}")

    def setAge(self, age):
        self.age = age

    def setMarks(self, marks):
        self.marks = marks

obj = StringManipulator()
obj.get_String()
obj.print_String()

rect = Rectangle(10, 5)
print(f"Area: {rect.compute_area()}")

male = Male()
female = Female()
print(male.getGender())   
print(female.getGender()) 

student = Student("Abhishek Poudel", "S400605")
student.setAge(24)
student.setMarks(85)
student.display()