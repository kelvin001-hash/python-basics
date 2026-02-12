#class-is a blueprint for creating of;
#objects-is an instance of a class
#objects-attributes and methods
#student attributes:what it has-name,age,course
#method-what it can do
class Student:
    #constructor
    #its automatically called when creating an object
    def __init__(self,name,age,course):
        self.name = name
        self.age = age
        self.course = course

    def __str__(self):
            return f"my name is {self.name} and my age is {self.age} and course is {self.course}"
    def getemail(self):
        return f'{self.name} @emobilis.co.ke'
#a method that displays student name and course
    def display_info(self):
        return f"my student name is {self.name} and im learning {self.course}"
#creating an object
#objectname=classname(values)
student1=Student("Kelvin","18","Full stack")
#another object
student2=Student("Mary","19","Data Science")
print(student1)
print(student2)
#another object
student3=Student("Sophia","20","computer science")
print(student3)
#access the values
print(student1.name)
print(student1.age)
print(student2.name)
print(student2.age)
#callimg the getemail()
print(student1.getemail())
print(student2.getemail())
#calling the display info
print(student1.display_info())
print(student2.display_info())
print(student3.display_info())

