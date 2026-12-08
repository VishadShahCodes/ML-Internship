from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

    @abstractmethod
    def perimeter(self):
        pass

class Rectangle(Shape):
    def __init__(self, length: float, width: float):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width

    def perimeter(self):
        return 2 * (self.length + self.width)

    def __str__(self):
        return f"Rectangle(length={self.length}, width={self.width})"

class Circle(Shape):
    def __init__(self, radius: float):
        self.radius = radius

    def area(self):
        return round(3.14 * self.radius ** 2, 2)

    def perimeter(self):
        return round(2 * 3.14 * self.radius, 2)

    def __str__(self):
        return f"Circle(radius={self.radius})"

shapes = [Rectangle(length=4, width=6), Circle(radius=5)]

for shape in shapes:
    print(shape)
    print(f"area={shape.area()}, perimeter={shape.perimeter()}")

try:
    shape = Shape()
except TypeError:
    print('Cannot create an object of an abstract class')