# 7. Using super() in Single Inheritance

class Shape:
    def __init__(self, color):
        self.color = color

class Circle(Shape):
    def __init__(self, color, radius):
        super().__init__(color)
        self.radius = radius

c = Circle("red", 5)
print(c.color)
print(c.radius)
