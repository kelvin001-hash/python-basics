#conditional statements
"""
if statement--specifies a block of code to be executed if a given condition is true
if condition:
    block of code to be executed if condition is true
"""
m=10
if m<5:
    print(f"{m} is less than 20")
#if...else
"""
if condition:
    block of code to be executed if condition is true:
else:
        block of code to be executed if condition is false:
    """
age=12
if age<18:
    print("you are eligible to vote")
else:
    print("you are not eligible to vote")
#get user input and if they are eligible to drive
user_age=int(input("Enter your age"))
if user_age>=18:
    print("you can drive")
else:
    print("you cannot drive")
#a program that asks user to enter a number
#and checks if number is even or add evennum%2==0
num=int(input("Enter a number"))
if num%2==0:
    print(f"{num} is even")
else:
    print(f"{num} is an odd number")
#a program that asks user for two numbers
#and checks the greater of the two numbers
#a program that asks user for numbers and checks if its
#positive,negative or zero
if num%2==0:
    print(f"{num} is odd")
else:
    print(f"{num} is even")
if num>1:
        print(f"{num} is positive")
elif num<1:
        print(f"{num} is negative")
else:
    print(f"zero")






