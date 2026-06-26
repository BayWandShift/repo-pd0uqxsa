"""Date validation utilities."""


def is_valid_date(year: int, month: int, day: int) -> bool:
    """Check if a date is valid.

    Args:
        year: The year (must be positive).
        month: The month (1-12).
        day: The day (1-31 depending on month).
    """
    if year < 1:
        return False
    if month < 1 or month > 12:
        return False
    if day < 1:
        return False
    max_day = days_in_month(year, month)
    return day <= max_day


def is_leap_year(year: int) -> bool:
    """Check if a year is a leap year."""
    if year % 400 == 0:
        return True
    if year % 100 == 0:
        return False
    if year % 4 == 0:
        return True
    return False


def days_in_month(year: int, month: int) -> int:
    """Return the number of days in a given month.

    Raises:
        ValueError: If month is not between 1 and 12.
    """
    if month < 1 or month > 12:
        raise ValueError("Month must be between 1 and 12")
    days_per_month = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    if month == 2 and is_leap_year(year):
        return 29
    return days_per_month[month - 1]
