import pytest
from src.triangle import Triangle


@pytest.mark.parametrize(
    ("side_a", "side_b", "side_c", "area"),
    [
        pytest.param(3, 4, 5, 6, id="triangle:sides_integer_for_area"),
        pytest.param(2.5, 3.5, 4.0, 4.33, id="triangle:sides_float_for_area"),
    ],
)
def test_triangle_area(side_a, side_b, side_c, area):
    triangle = Triangle(side_a=side_a, side_b=side_b, side_c=side_c)
    assert round(triangle.get_area(), 2) == area


@pytest.mark.parametrize(
    ("side_a", "side_b", "side_c", "perimeter"),
    [
        pytest.param(3, 4, 5, 12, id="triangle:sides_integer_for_perimeter"),
        pytest.param(2.5, 3.5, 4.0, 10.0, id="triangle:sides_float_for_perimeter"),
    ],
)
def test_triangle_perimeter(side_a, side_b, side_c, perimeter):
    triangle = Triangle(side_a=side_a, side_b=side_b, side_c=side_c)
    assert round(triangle.get_perimeter(), 2) == perimeter


@pytest.mark.parametrize(
    ("side_a", "side_b", "side_c"),
    [
        pytest.param(0, 1, 1, id="triangle:zero_a"),
        pytest.param(1, 0, 1, id="triangle:zero_b"),
        pytest.param(1, 1, 0, id="triangle:zero_c"),
        pytest.param(-1, 1, 1, id="triangle:negative_a"),
        pytest.param(1, -1, 1, id="triangle:negative_b"),
        pytest.param(1, 1, -1, id="triangle:negative_c"),
    ],
)
def test_triangle_invalid_sides(side_a, side_b, side_c):
    with pytest.raises(ValueError):
        Triangle(side_a, side_b, side_c)


@pytest.mark.parametrize(
    ("side_a", "side_b", "side_c"),
    [
        pytest.param(1, 2, 3, id="triangle:degenerate_triangle"),
        pytest.param(1, 1, 3, id="triangle:not_exists"),
    ],
)
def test_triangle_not_exists(side_a, side_b, side_c):
    with pytest.raises(ValueError):
        Triangle(side_a, side_b, side_c)