#list -a collection of items stored in one variable
#list are ordered,changeble and allow duplicates
students=["John","Michael","Sarah","Jackson","Teresia"]
print(students)
print(type(students))
mynum=[39,89,78,64,98]
print(mynum)
print(type(mynum))
#list constructor lis()
mycourses=list(("html","css","python","boostrap"))
print(mycourses)
print(type(mycourses))
#access list item
print(students[1])
print(mycourses[2])
print(mycourses[-1])
#list method len(),insert(),remove()
#len
print(len(students))
print(len(students))
#append()-adds an item at the end
students.append("John")
print(students)
#remove()-removes an item
students.remove("Michael")
print(students)
#insert()-adds item at given index
students.insert(2,"Sarah")
print(students)
#pop(),sort()
#pop()
students.pop()
print(students)
#sort()
students.sort()
print(students)
#loop
for a in students:
    print(a)
for x in mycourses:
    print(x)
