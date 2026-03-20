import pytest
from src.rectangle import Rectangle


@pytest.mark.parametrize(
    ("side_a", "side_b", "area"),
    [
        pytest.param(3, 5, 15, id="rectangle:sides_integer_for_area"),
        pytest.param(3.5, 5.5, 19.25, id=":sides_float_for_area"),
    ],
)
def test_rectangle_area(side_a, side_b, area):
    rectangle = Rectangle(side_a=side_a, side_b=side_b)
    assert rectangle.get_area() == area


@pytest.mark.parametrize(
    ("side_a", "side_b", "perimeter"),
    [
        pytest.param(3, 5, 16, id="rectangle:sides_integer_for_perimeter"),
        pytest.param(3.5, 5.5, 18.0, id="sides_float_for_perimeter"),
    ],
)
def test_rectangle_perimeter(side_a, side_b, perimeter):
    rectangle = Rectangle(side_a=side_a, side_b=side_b)
    assert rectangle.get_perimeter() == perimeter


@pytest.mark.parametrize(
    ("side_a", "side_b"),
    [
        pytest.param(0, 5, id="rectangle:zero_a"),
        pytest.param(5, 0, id="rectangle:zero_b"),
        pytest.param(-1, 5, id="rectangle:negative_a"),
        pytest.param(5, -1, id="rectangle:negative_b"),
    ],
)
def test_rectangle_invalid_sides(side_a, side_b):
    with pytest.raises(ValueError):
        Rectangle(side_a, side_b)


