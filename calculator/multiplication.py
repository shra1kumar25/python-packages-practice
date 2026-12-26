"""Multiplication operations for the calculator."""


def multiply(a: float, b: float) -> float:
    """Return the product of two numbers."""

    if isinstance(a, bool) or isinstance(b, bool):
        raise TypeError("Boolean values are not allowed")

    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        raise TypeError("Inputs must be integers or floats")

    return a * b
