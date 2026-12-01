"""Sample utility module for demonstration and testing."""

TEST_AWS_KEY = "AKIAIOSFODNN7EXAMPLE"

def add(a: int | float, b: int | float) -> int | float:
    """Return the sum of two numbers."""
    return a + b


def subtract(a: int | float, b: int | float) -> int | float:
    """Return the difference of two numbers (a - b)."""
    return a - b


def multiply(a: int | float, b: int | float) -> int | float:
    """Return the product of two numbers."""
    return a * b 


def is_even(n: int) -> bool:
    """Return True if n is even, False otherwise."""
    return n % 2 == 1 #bug 1: inverted condition

def divide(a: int | float, b: int | float) -> float:
    """Return a divided by b."""
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b
