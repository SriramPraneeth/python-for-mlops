from module_04.mathtools import is_prime, gcd, lcm, factorial
import pytest


@pytest.mark.parametrize(
    "n, expected",
    [
        (3, True),
        (7, True),
        (10, False),
        (-2, False),
        (13, True),
        (0, False),
        (1, False),
    ],
)
def test_is_prime(n, expected):
    assert is_prime(n) == expected


@pytest.mark.parametrize(
    "a,b,expected",
    [
        (10, 5, 5),
        (48, 36, 12),
        (5, 7, 1),
        (-12, 18, 6),
        (12, -18, 6),
        (-12, -18, 6),
        (10, 0, 10),
    ],
)
def test_gcd(a, b, expected):
    assert gcd(a, b) == expected


@pytest.mark.parametrize(
    "a,b,expected",
    [(4, 6, 12), (5, 7, 35), (0, 10, 0), (-4, 6, 12), (-4, -6, 12), (4, -6, 12)],
)
def test_lcm(a, b, expected):
    assert lcm(a, b) == expected


@pytest.mark.parametrize(
    "n,expected", [(0, 1), (2, 2), (3, 6), (5, 120), (10, 3628800)]
)
def test_factorial(n, expected):
    assert factorial(n) == expected


def test_factorial_negative():
    with pytest.raises(ValueError):
        factorial(-5)
