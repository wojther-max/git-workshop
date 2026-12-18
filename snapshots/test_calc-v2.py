import pytest

import calc


def test_add():
    assert calc.add(2, 3) == 5


def test_subtract():
    assert calc.subtract(2, 3) == -1


def test_multiply():
    assert calc.multiply(4, 2.5) == 10


def test_divide():
    assert calc.divide(9, 3) == 3


def test_divide_by_zero_fails():
    with pytest.raises(ZeroDivisionError):
        calc.divide(1, 0)


def test_power():
    assert calc.power(2, 10) == 1024


def test_sqrt():
    assert calc.sqrt(9) == 3


def test_sqrt_of_negative_number_fails():
    with pytest.raises(ValueError):
        calc.sqrt(-1)
