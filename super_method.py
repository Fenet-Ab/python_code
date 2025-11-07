class Shape:
    def __init__(self,color,filled):
        self.color=color
        self.filled=filled

class Circle(Shape):
    def __init__(self,radius,color,filled):
        super().__init__(color,filled)
        self.radius=radius


class Square(Shape):
    def __init__(self,filled,color,width):
        super().__init__(color, filled)
        self.width=width
class Triangle(Shape):
    def __init__(self,filled,color,width,height):
        super().__init__(color, filled)
        self.width=width
        self.height=height
circle=Circle(color="red",radius=3,filled=True)
print(f"circle color is {circle.color},circle radius {circle.radius} is filled {circle.filled}")
