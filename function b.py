#function with return keyword returns a value

#function that adds two numbers and returns the sum
def addTwoNumbers(num1, num2):
    sum = num1 + num2
    return sum
#calling the function and storing the returned value in a variable
result=addTwoNumbers(10,20)
print("the sum is ",result)
#way.2
print(addTwoNumbers(49,37))
#function that multiplies two numbers
def multiplyTwoNumbers(a,b):
    return a*b
#calling the function
print(multiplyTwoNumbers(85,56))
product = multiplyTwoNumbers(10,20)
print("the product is",product)
#function that determines even or odd numbers
def evenOrodd(x):
    if x % 2 == 0:
        print(x,"even number")
    else:
        print(x,"odd number")
evenOrodd(8)
evenOrodd(7)
#function that print student name and course
def student_info(name,course):
     return f" student name is:{name} and studying:{course}"
#calling the function
print(student_info(name="Kelvin",course="Full stack"))
print(student_info(name="Wilson",course="Data science"))
#a function that finds the maximum of two numbers
def maximum(c,d):
    return max(c,d)
#calling the function
print(maximum(10,20))