# 9. Polymorphism with Methods

import math

class Shape:
    def area(self):
        return NotImplemented

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return math.pi * self.radius ** 2

class Square(Shape):
    def __init__(self, side):
        self.side = side

    def area(self):
        return self.side ** 2

shapes = [Circle(5), Square(4), Circle(3)]
for s in shapes:
    print(f"{s.__class__.__name__}: area = {s.area():.2f}")
