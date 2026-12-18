from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self):
        pass
    
    def describe(self):
        return "This is a shape"
    
class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14159 * (self.radius ** 2)

shapes = [Rectangle(3, 4), Circle(5)]

for shape in shapes:
    print(f"The area of the {type(shape).__name__} is {shape.area()}")
