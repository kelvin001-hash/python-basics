#dictionary-stores data in key value pairs
student={
    "name": "Mike",
    "age": 20,
    "city": "Mombasa"
}
print(student)
print(type(student))
#accessing the values
print(student["name"])
print(student["city"])
#change value
student["city"] = "Nairobi"
print(student)
#adding key:value
student["course"] = "Full stack"
print(student)
#all values values()
print(student.values())
#items()
print(student.items())
#loop through the keys
#keys
for a in student.keys():
    print(a)
#loop through all values:
#values
for v in student.values():
    print(v)
#loop through all keys and values
for x,y in student.items():
    print(x,".",y)