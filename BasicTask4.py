class Figure:
    def area(self):
        raise NotImplementedError("Метод area() должен быть переопределен")

    def perimeter(self):
        raise NotImplementedError("Метод perimeter() должен быть переопределен")

class Rectangle(Figure):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)

rect = Rectangle(5, 3)
print(f"Площадь: {rect.area()}")        # Площадь: 15
print(f"Периметр: {rect.perimeter()}")  # Периметр: 16