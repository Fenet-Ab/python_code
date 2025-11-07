from abc import ABC, abstractmethod


class Shape(ABC):
    @abstractmethod
    def area(self):
        pass
class Circle(Shape):
    def __init__(self,radius):
        self.radius=radius
    def area(self):
        print(f"the area of circle is {self.radius* self.radius*3.14}")
class Square(Shape):
    def __init__(self,side):
        self.side=side
    def area(self):
        print(f"the area of square is {self.side* self.side}")
class Triangle(Shape):
    def __init__(self,side,height):
        self.side=side
        self.height=height
    def area(self):
        print(f"the area of triangle is {self.side* self.height/2}")

shapes=[Circle(2),Square(2),Triangle(2,3)]
for shape in shapes:
    shape.area()