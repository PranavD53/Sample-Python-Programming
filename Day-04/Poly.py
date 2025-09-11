#Manager overrides Employee
class Employee:
    def __init__(self,name,sal):
        self.name=name
        self.sal=sal
    def display(self):
        print("Employee Name: ",self.name)
        print("Salary: ",self.sal)

class Manager(Employee):
    def __init__(self,name,sal,dept):
        super().__init__(name,sal)
        self.dept=dept
    def display(self):
        print("Manager Name: ",self.name)
        print("Salary: ",self.sal)
        print("Department: ",self.dept)

o1= Employee("E",500000)
o2= Manager("M",750000,"IT")
o1.display()
o2.display()