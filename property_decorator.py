#@property = Decorator used to define a method as a property (it can be accessed like an attribute)
#Benefit:Add additional logic when read,write or delete attributes
#gives you getter,setter and delete method
class Rectangle:
    def __init__(self,width,height):
        self._width=width
        self._height=height
    @property
    def width(self):
        pass

    @property
    def height(self):
        pass
rectangle=Rectangle(10,20)
print(rectangle.width)