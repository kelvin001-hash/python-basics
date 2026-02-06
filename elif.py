#elif-to test for multiple conditions
"""
if..elif..else
if condition1:
   block of code to be executed if condition1 is true
elif condition2:
   block of code to be executed if condition2 is true
else:
    block of code to be executed if neither of conditions are true
"""
#a program that asks user marks then prints the grade
#80-100-A
#70-80-B
#60-70-C
#50-60-D
#Else fail
marks=int(input("Enter your marks:"))
if marks>=80 and marks<=100:
    print("Grade A")
elif marks>=70 and marks<80:
    print("Grade B")
elif marks>=60 and marks<70:
    print("Grade C")
elif marks>=50 and marks<60:
    print("Grade D")
else :
    print("fail")
#a program that asks user for age then
#18-25=Young adult
#25-40-Adult
#40-60-Mature adult
#60>-elderly
#<18-baby
age=int(input("Enter your age:"))
if age>=18 and age<=25:
    print("You are a young adult")
if age>=25 and age<40:
    print("You are an adult")
if age>=40 and age<60:
    print("You are a mature adult")
if age>=60:
    print("You are an elder")
if age<18:
    print("You are a baby")