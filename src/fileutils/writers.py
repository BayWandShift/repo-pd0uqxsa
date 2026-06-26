"""File writing utilities."""

import json
from pathlib import Path


def write_lines(filepath: str, lines: list[str], newline: str = "\n") -> None:
    """Write a list of lines to a file.

    Args:
        filepath: Path to the file.
        lines: Lines to write.
        newline: Line separator to use.

    Raises:
        TypeError: If lines contains non-string items.
        OSError: If the file cannot be written.
    """
    path = Path(filepath)
    for i, line in enumerate(lines):
        if not isinstance(line, str):
            raise TypeError(
                f"All items in lines must be strings, got {type(line).__name__} at index {i}"
            )
    path.parent.mkdir(parents=True, exist_ok=True)
    try:
        path.write_text(newline.join(lines) + newline)
    except OSError as e:
        raise OSError(f"Failed to write file '{filepath}': {e}") from e


def write_json(filepath: str, data: dict | list, indent: int = 2) -> None:
    """Write data to a JSON file.

    Args:
        filepath: Path to the file.
        data: Data to serialize as JSON.
        indent: Number of spaces for indentation.

    Raises:
        TypeError: If data is not JSON-serializable.
        OSError: If the file cannot be written.
    """
    path = Path(filepath)
    path.parent.mkdir(parents=True, exist_ok=True)
    try:
        content = json.dumps(data, indent=indent) + "\n"
    except TypeError as e:
        raise TypeError(f"Data is not JSON-serializable for file '{filepath}': {e}") from e
    try:
        path.write_text(content)
    except OSError as e:
        raise OSError(f"Failed to write file '{filepath}': {e}") from e
