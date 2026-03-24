import math
from src.figure import Figure


class Triangle(Figure):
    def __init__(self, side_a: int | float, side_b: int | float, side_c: int | float):
        super().__init__()
        if side_a <= 0 or side_b <= 0 or side_c <= 0:
            raise ValueError("Triangle with given sides cannot exist")

        # Triangle inequality: sum of any two sides must be greater than the third
        if side_a + side_b <= side_c or side_a + side_c <= side_b or side_b + side_c <= side_a:
            raise ValueError("Triangle with given sides cannot exist")

        self.side_a = side_a
        self.side_b = side_b
        self.side_c = side_c


    def get_area(self):
        p = self.get_perimeter() / 2
        area = math.sqrt(p * (p - self.side_a) * (p - self.side_b) * (p - self.side_c))
        return area


    def get_perimeter(self):
        perimetr = self.side_a + self.side_b + self.side_c
        return perimetr


