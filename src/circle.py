import math
from src.figure import Figure


class Circle(Figure):
    def __init__(self, radius:int | float):
        super().__init__()
        if radius < 0:
            raise ValueError(f"Circle must have positive radius")
        self.radius = radius


    def get_area(self):
        return math.pi * (self.radius ** 2) #тут мона возведение в степ функц испол


    def get_perimeter(self):
        return 2.0 * math.pi * self.radius