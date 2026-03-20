import math
import pytest

from src.rectangle import Rectangle
from src.square import Square
from src.triangle import Triangle
from src.circle import Circle

@pytest.mark.parametrize(
    ("figure_1", "figure_2", "result"),
    [
        pytest.param(Rectangle(2, 5), Square(10), 110, id="add_area:rectangle_and_square"),
        pytest.param(Triangle(13, 14, 15), Square(10), 184, id="add_area:triangle_and_square"),
        pytest.param(Circle(3), Rectangle(2, 5), math.pi * 9 + 10, id="add_area:circle_and_rectangle"),
    ],
)
def test_add_area(figure_1, figure_2, result):
    assert figure_1.add_area(figure_2) == result


@pytest.mark.parametrize(
    "invalid_figure",
    [
        pytest.param(123, id="add_area:only_one_figure"),
        pytest.param("text", id="add_area:string"),
        pytest.param(None, id="add_area:none"),
    ],
)
def test_add_area_invalid_argument(invalid_figure):
    rectangle = Rectangle(2, 5)
    with pytest.raises(ValueError):
        rectangle.add_area(invalid_figure)