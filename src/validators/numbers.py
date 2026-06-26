"""Number validation utilities."""


def is_prime(n: int) -> bool:
    """Check if a number is prime.

    Args:
        n: Integer to check.

    Returns:
        True if n is prime, False otherwise.
    """
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    for i in range(3, int(n**0.5) + 1, 2):
        if n % i == 0:
            return False
    return True


def is_even(n: int) -> bool:
    """Check if a number is even."""
    return n % 2 == 0


def is_positive(n: float) -> bool:
    """Check if a number is positive (greater than zero)."""
    return n > 0


def in_range(n: float, low: float, high: float) -> bool:
    """Check if a number is within a range (inclusive).

    Raises:
        ValueError: If low is greater than high.
    """
    if low > high:
        raise ValueError("low must be less than or equal to high")
    return low <= n <= high
