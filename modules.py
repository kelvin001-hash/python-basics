#a module is a python file that can contain function that we can reuse
#built in modules
import math as m
import random
import datetime
print(m.sqrt(25))
print(m.pi)
print(m.pow(2,3))
print(m.ceil(3.47))
print(random.randint(1,15))
#today's date and time
print(datetime.datetime.now())
today=(datetime.datetime.now())
print(today.year)
print(today.month)
print(today.hour)