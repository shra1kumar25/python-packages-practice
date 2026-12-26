"""Subtraction operations for the calculator."""


def sub(a: float, b: float) -> float:
    """Return the difference between two numbers."""

    if isinstance(a, bool) or isinstance(b, bool):
        raise TypeError("Boolean values are not allowed")

    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        raise TypeError("Inputs must be integers or floats")

    return a - b
