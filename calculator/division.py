"""Division operations for the calculator."""


def divide(a: float, b: float) -> float:
    """Return the quotient of two numbers."""

    if isinstance(a, bool) or isinstance(b, bool):
        raise TypeError("Boolean values are not allowed")

    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        raise TypeError("Inputs must be integers or floats")

    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero")

    return a / b
