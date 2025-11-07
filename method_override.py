class Shape:
    def __init__(self,color):
        self.color=color
    def get_color(self):
        return self.color
class Circle(Shape):
    def __init__(self,radius,color):
        self.radius=radius
        super().__init__(color)
    def get_color(self):
        return f"the color is {self.color}"
circle=Circle(3,"red")
print(circle.get_color())