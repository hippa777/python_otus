import pytest
from src.circle import Circle


@pytest.mark.parametrize(
    ("radius", "area"),
    [
        pytest.param(3, 28.27, id="circle:radius_integer_for_area"),
        pytest.param(2.5, 19.63, id="circle:radius_float_for_area"),
    ],
)
def test_circle_area(radius, area):
    circle = Circle(radius=radius)
    assert round(circle.get_area(), 2) == area


@pytest.mark.parametrize(
    ("radius", "perimeter"),
    [
        pytest.param(3, 18.85, id="circle:radius_integer_for_perimeter"),
        pytest.param(2.5, 15.71, id="circle:radius_integer_for_perimeter"),
    ],
)
def test_circle_perimeter(radius, perimeter):
    circle = Circle(radius=radius)
    assert round(circle.get_perimeter(), 2) == perimeter


@pytest.mark.parametrize(
    "radius",
    [
        pytest.param(-1, id="circle:radius_negative_integer"),
        pytest.param(-2.5, id="circle:radius_negative_float"),
    ],
)
def test_circle_invalid_radius(radius):
    with pytest.raises(ValueError):
        Circle(radius)