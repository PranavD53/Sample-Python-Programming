#Create Student CLass

class Student:
    def __init__(self,name,roll,marks):
        self.name=name
        self.roll=roll
        self.marks=marks
    def display(self):
        print("Name: ",self.name)
        print("Roll Number: ",self.roll)
        print("Marks: ",self.marks)

o1= Student("Abhi","568",89)
o2= Student("Pranav","5B3",86)
o1.display()
o2.display()