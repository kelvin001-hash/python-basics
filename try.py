#try  ..except
"""
   #block of code that might cause an error
   except:
       #code that runs if error happens
"""
try:
    num = int(input("enter a number"))
    print(20 / num)
except ZeroDivisionError:
    print("You can't divide by zero")
#file not found
try:
    x=open("abcd.txt","r")
    print(x.read())
except FileNotFoundError:
    print("file not found")
