"""Type validation utilities."""


def is_integer(value: str) -> bool:
    """Check if a string represents a valid integer."""
    try:
        int(value)
        return True
    except (ValueError, TypeError):
        return False


def is_float(value: str) -> bool:
    """Check if a string represents a valid float."""
    try:
        float(value)
        return True
    except (ValueError, TypeError):
        return False


def is_numeric_string(value: str) -> bool:
    """Check if a string represents any numeric value (int or float)."""
    return is_integer(value) or is_float(value)


def is_boolean_string(value: str) -> bool:
    """Check if a string represents a boolean value."""
    try:
        return value.lower() in ("true", "false", "yes", "no", "1", "0")
    except (AttributeError, TypeError):
        return False
