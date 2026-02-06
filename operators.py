#operators
#arithmetic operators-+,-,*
x=10
y=20
#addition +
print(f"the sum of{x} and {y} is {x+y}")
#subtraction -
sub=y-x
print("the difference btwn",y,"and",x,"is",sub)
#multiplication *
print(f"the product of {x} and {y} is {x*y}")
#division /
print(f"the division of {y} by {x} is {y/x}")
#modulus-%-remainder of division
z=15
print(f"the remainder of quotient of {z} and {x} is {z%y}")
#power **
print(f"{x} power 2 is {x**2}")
#comparison operators <,>,<=,>=,==,!=
#greater than >
print(f"is{x} greater than {y}? {x>y}")
#less than <
print(f"is{x} less than {y}? {x<y}")
#equal to ==
print(f"is{x} equal to {y}? {x==y}")
#greater than or equal to >=
print(f"is{x} greater than or equal to {y}? {x>=y}")
#less than or equal to <=
print(f"is{x} less than or equal to {y}? {x<=y}")
#not equal to !=
print(f"is{x} not equal to {y}? {x!=y}")
#logical operators-AND,OR AND NOT
#AND-returns true if both expressions are true
z=3
print(z<10 and z>1)
print(z>5 and z<1)
#or-returns true if one expression is true
print(z>5 or z>1)
#not-return the reverse
print(not(z>5))
#ASSIGNMENT OPERATORS =,+=,-=
a=20
print(a)
#+=
a+=5 #a=a+5
print(a)
#-=
a-=3 #a=a-3
print(a)