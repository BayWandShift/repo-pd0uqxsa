"""File writing utilities."""

import json
from pathlib import Path


def write_lines(filepath: str, lines: list[str], newline: str = "\n") -> None:
    """Write a list of lines to a file.

    Args:
        filepath: Path to the file.
        lines: Lines to write.
        newline: Line separator to use.
    """
    path = Path(filepath)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(newline.join(lines) + newline)


def write_json(filepath: str, data: dict | list, indent: int = 2) -> None:
    """Write data to a JSON file.

    Args:
        filepath: Path to the file.
        data: Data to serialize as JSON.
        indent: Number of spaces for indentation.
    """
    path = Path(filepath)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=indent) + "\n")
