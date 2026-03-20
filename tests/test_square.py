import pytest
from src.square import Square


@pytest.mark.parametrize(
    ("side_a", "area"),
    [
        pytest.param(5, 25, id="square:side_a_integer_for_area"),
        pytest.param(2.5, 6.25, id="square:side_a_float_for_area"),
    ],
)
def test_square_area(side_a, area):
    square = Square(side_a=side_a)
    assert round(square.get_area(), 2) == area


@pytest.mark.parametrize(
    ("side_a", "perimeter"),
    [
        pytest.param(5, 20, id="square:side_a_integer_for_perimeter"),
        pytest.param(2.5, 10.0, id="square:side_a_float_for_perimeter"),
    ],
)
def test_square_perimeter(side_a, perimeter):
    square = Square(side_a=side_a)
    assert round(square.get_perimeter(), 2) == perimeter


@pytest.mark.parametrize(
    "side_a",
    [
        pytest.param(0, id="square:side_a_zero"),
        pytest.param(-1, id="square:side_a_negative_integer"),
        pytest.param(-2.5, id="square:side_a_negative_float"),
    ],
)
def test_square_invalid_side(side_a):
    with pytest.raises(ValueError):
        Square(side_a)
