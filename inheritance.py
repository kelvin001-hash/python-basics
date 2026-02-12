#super/parent class
class Animal:
    def __init__(self, name):
        self.name = name
    def speak(self):
        return f"hello"
    def parentmethod(self):
        return f"hello from parent method"
#child or subclass
class Dog(Animal):
    def childmethod(self):
        return f"hello from child method"
    def speak(self):
        return f"bark bark"
#add another cat child class
#create a cat object
class Cat(Animal):
    def __init__(self, name):
        self.name = name
    def speak(self):
        return f"hello"
    def parentmethod(self):
        return f"hello from parent method"
#child or subclass
class Cat(Animal):
    def childmethod(self):
        return f"hello from child method"
#add a speak method in cat class
    def speak(self):
        return f"purr purr"
#create an object
mycat= Cat("Whiskers")
print(mycat.name)
#calling a method from superclass
print(mycat.parentmethod())
#overides the parent speak method
print(mycat.speak())
#calling a method in child class
print(mycat.childmethod())
#create an object
mydog = Dog("Simba")
print(mydog.name)
#calling a method from super class
print(mydog.parentmethod())
#overides the parent speak method
print(mydog.speak())
#calling a method in child class
print(mydog.childmethod())


#call the speak method
#create an employee class