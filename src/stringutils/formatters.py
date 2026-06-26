"""String formatting utilities."""


def truncate(text: str, max_length: int, suffix: str = "...") -> str:
    """Truncate a string to a maximum length with a suffix.

    Raises:
        ValueError: If max_length is less than the length of the suffix.
    """
    if max_length < len(suffix):
        raise ValueError("max_length must be at least as long as the suffix")
    if len(text) <= max_length:
        return text
    return text[: max_length - len(suffix)] + suffix


def pad_left(text: str, width: int, fill_char: str = " ") -> str:
    """Pad a string on the left to a given width.

    Raises:
        ValueError: If fill_char is not a single character.
    """
    if len(fill_char) != 1:
        raise ValueError("fill_char must be a single character")
    return text.rjust(width, fill_char)


def pad_right(text: str, width: int, fill_char: str = " ") -> str:
    """Pad a string on the right to a given width.

    Raises:
        ValueError: If fill_char must be a single character.
    """
    if len(fill_char) != 1:
        raise ValueError("fill_char must be a single character")
    return text.ljust(width, fill_char)


def wrap_text(text: str, width: int) -> list[str]:
    """Wrap text into lines of a given width.

    Splits on word boundaries where possible.

    Raises:
        ValueError: If width is less than 1.
    """
    if width < 1:
        raise ValueError("Width must be at least 1")
    words = text.split()
    lines: list[str] = []
    current_line: list[str] = []
    current_length = 0

    for word in words:
        if current_length + len(word) + (1 if current_line else 0) <= width:
            current_line.append(word)
            current_length += len(word) + (1 if len(current_line) > 1 else 0)
        else:
            if current_line:
                lines.append(" ".join(current_line))
            current_line = [word]
            current_length = len(word)

    if current_line:
        lines.append(" ".join(current_line))

    return lines
