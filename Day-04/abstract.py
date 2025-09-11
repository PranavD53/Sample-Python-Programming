'''Create an abstract class Shape that defines:
 
An abstract method area() (no implementation).
Create two child classes that inherit from Shape:
Rectangle → has attributes length, breadth, and implements area().
Circle → has attribute radius, and implements area().
Task:
Define the abstract class Shape using the abc module.
Implement Rectangle and Circle classes by providing their own version of area().
Create one object of Rectangle and one of Circle, then display their areas.
'''
from abc import ABC, abstractmethod
import math
class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

class Rectangle(Shape):
    def __init__(self,l,b):
        self.l=l
        self.b=b
    def area(self):
        print("Area of rectangle is ",self.l*self.b)

class Circle(Shape):
    def __init__(self,r):
        self.r=r
    def area(self):
        print("Area of circle is ",math.pi*self.r*self.r)

o1=Rectangle(10,20)
o2=Circle(7)
o1.area()
o2.area()
