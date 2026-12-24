# # Object oriented programming
# Define a Employee class with attributes role, department, & salary.
# This class also have a show_detail() method.
# Create a Engineer class that  inherits  properties  from employee to engineer         
# attributes name & age.

class Employee :

    def __init__(self, role, department, salary) :
        self.role = role
        self.department = department
        self.salary = salary

    def show_detail(self) :
        print("name:", self.name)
        print("age:", self.age)
        print("role:", self.role)
        print("department:" , self.department)
        print("salary:", self.salary)

class Engineer(Employee) :

    def __init__(self,name,age) :
        self.name = name
        self.age = age
        super().__init__("Acoountant","Finance",45000)
    

s1 = Engineer("Yashpal",20)
s1.show_detail()
