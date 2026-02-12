class employee:
    def __init__(self,first_name,last_name,employee_id,age,salary):
        self.first_name = first_name
        self.last_name = last_name
        self.employee_id = employee_id
        self.salary = salary
        self.email=f("first_name(),last_name()}@company.com")
    def get_full_name(self):
        return f"{self.first_name} {self.last_name}"
#creating an object of the employee class
new_hire=("Alice","Bob","DEV-006","26","95000")
#print the object
print("Employee Record")
print(new_hire)