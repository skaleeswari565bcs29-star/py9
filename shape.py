import math

class Shapes:

    def calculate_area(self):
        print("Area calculation")

    def calculate_perimeter(self):
        print("Perimeter calculation")


class Circle(Shapes):

    def __init__(self, radius):
        self.radius = radius

    def calculate_area(self):
        print("Area of Circle =", math.pi * self.radius * self.radius)

    def calculate_perimeter(self):
        print("Perimeter of Circle =", 2 * math.pi * self.radius)


class Rectangle(Shapes):

    def __init__(self, length, breadth):
        self.length = length
        self.breadth = breadth

    def calculate_area(self):
        print("Area of Rectangle =", self.length * self.breadth)

    def calculate_perimeter(self):
        print("Perimeter of Rectangle =", 2 * (self.length + self.breadth))


class Triangle(Shapes):

    def __init__(self, a, b, c):
        self.a = a
        self.b = b
        self.c = c

    def calculate_area(self):
        s = (self.a + self.b + self.c) / 2
        area = math.sqrt(s * (s-self.a) * (s-self.b) * (s-self.c))
        print("Area of Triangle =", area)

    def calculate_perimeter(self):
        print("Perimeter of Triangle =", self.a + self.b + self.c)


r = int(input("Enter radius: "))
C = Circle(r)

l = int(input("Enter length: "))
b = int(input("Enter breadth: "))
R = Rectangle(l, b)

print("Enter sides of triangle:")
a = int(input())
b = int(input())
c = int(input())

T = Triangle(a, b, c)

li = [C, R, T]

for i in li:
    i.calculate_area()
    i.calculate_perimeter()
    print()

print("\nMRO Tracing")
print("Circle MRO:", Circle.mro())
print("Rectangle MRO:", Rectangle.mro())
print("Triangle MRO:", Triangle.mro())
