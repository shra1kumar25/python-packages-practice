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


def test_addition_invalid_type():
    with pytest.raises(TypeError):
        add("10", 20)


def test_subtraction_invalid_type():
    with pytest.raises(TypeError):
        sub("20", 10)


def test_multiplication_invalid_type():
    with pytest.raises(TypeError):
        multiply("10", 5)


def test_division_invalid_type():
    with pytest.raises(TypeError):
        divide("20", 5)


def test_boolean_validation():
    with pytest.raises(TypeError):
        add(True, 10)
