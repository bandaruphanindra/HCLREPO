import math

class ShapeCalculator:
    def __init__(self):
        pass

    def rectangle_perimeter(self, length, width):
        return 2 * (length + width)

    def rectangle_area(self, length, width):
        return length * width

    def circle_perimeter(self, radius):
        return 2 * math.pi * radius

    def circle_area(self, radius):
        return math.pi * radius ** 2

    def triangle_perimeter(self, side1, side2, side3):
        return side1 + side2 + side3

    def triangle_area(self, side1, side2, side3):
        s = (side1 + side2 + side3) / 2
        return math.sqrt(s * (s - side1) * (s - side2) * (s - side3))

# Example usage:
calculator = ShapeCalculator()

# Rectangle
rectangle_length = 5
rectangle_width = 3
rectangle_perimeter = calculator.rectangle_perimeter(rectangle_length, rectangle_width)
rectangle_area = calculator.rectangle_area(rectangle_length, rectangle_width)

# Circle
circle_radius = 4
circle_perimeter = calculator.circle_perimeter(circle_radius)
circle_area = calculator.circle_area(circle_radius)

# Triangle
triangle_side1 = 3
triangle_side2 = 4
triangle_side3 = 5
triangle_perimeter = calculator.triangle_perimeter(triangle_side1, triangle_side2, triangle_side3)
triangle_area = calculator.triangle_area(triangle_side1, triangle_side2, triangle_side3)

# Output results
print(f"Rectangle Perimeter: {rectangle_perimeter}")
print(f"Rectangle Area: {rectangle_area}")

print(f"Circle Perimeter: {circle_perimeter}")
print(f"Circle Area: {circle_area}")

print(f"Triangle Perimeter: {triangle_perimeter}")
print(f"Triangle Area: {triangle_area}")
