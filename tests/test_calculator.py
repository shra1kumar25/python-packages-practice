import pytest

from calculator import add, sub, multiply, divide


def test_addition():
    assert add(10, 20) == 30


def test_subtraction():
    assert sub(20, 10) == 10


def test_multiplication():
    assert multiply(10, 20) == 200


def test_division():
    assert divide(20, 5) == 4


def test_division_by_zero():
    with pytest.raises(ZeroDivisionError):
        divide(10, 0)