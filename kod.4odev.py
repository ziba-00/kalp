class Shape:
    def __init__(self, color):
        self.color = color

    def color(self):
        return self.color
class Rectangle(Shape):
    def __init__(self, color, width, height):
        super().__init__(color)
        self.width = width
        self.height = height

    @property
    def area(self):
        return self.width * self.height

class Circle(Shape):
    def __init__(self, color, radius):
        super().__init__(color)
        self.radius = radius

    @property
    def area(self):
            return 3.14159 * (self.radius * self.radius)

rect1 = Rectangle(color="red", width=4, height=5)
rect2 = Rectangle(color="blue", width=10, height=5)

circle1 = Circle(color="green", radius=3)
circle2 = Circle(color="yellow", radius=7)

print("Rectangles: ")
print(f"Color: {rect1.color}, Area:{rect1.area}")
print(f"Color: {rect2.color}, Area:{rect2.area}")

print("Circles: ")
print(f"Color: {circle1.color}, Area:{circle1.area}")
print(f"Color: {circle2.color}, Area:{circle2.area}")