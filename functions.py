#functions-performs a specific task
# def functionname:
        #block of code
#creating a function
def greet():
    print("hello goodmorning")
#calling the function
greet()
greet()
#another function
def demo():
    print("This is a python function")
#calling the function
demo()
#function with parameters
def greeting(first_name):
    print("hello goodmorning",first_name)
#calling the function
greeting(first_name="Kevin")
greeting(first_name="Karanja")
#function with multiple parameters
def chrome(name,age=17):
    print(f"hello {name} you are {age} years old")
#calling the function
chrome(name="Kevin",age=20)
chrome(name="Luke",age=18)
chrome(name="Harriet")
chrome(name="Mary")
#function that calculates area of rectangle
def areaOfRectangle(l,w):
    area=l*w
    print(f"area of rectangle with length{l} and width{w} is {area}")
#calling the function
areaOfRectangle(10,20)
areaOfRectangle(50,67)
#function that calculates area of a circle.3.14*r*r
def areaOfCircle(radius):
    area=3.14*radius**2
    print(f"area of circle with radius{radius} is {area}")
#calling the function
areaOfCircle(5)
areaOfCircle(10)