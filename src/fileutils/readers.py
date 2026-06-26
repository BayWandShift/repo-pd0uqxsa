"""File reading utilities."""

import csv
import json
from pathlib import Path


def read_lines(filepath: str, strip: bool = True) -> list[str]:
    """Read a file and return its lines as a list.

    Args:
        filepath: Path to the file.
        strip: Whether to strip whitespace from each line.

    Raises:
        FileNotFoundError: If the file does not exist.
    """
    path = Path(filepath)
    if not path.exists():
        raise FileNotFoundError(f"File not found: {filepath}")
    lines = path.read_text().splitlines()
    if strip:
        return [line.strip() for line in lines]
    return lines


def read_json(filepath: str) -> dict | list:
    """Read and parse a JSON file.

    Raises:
        FileNotFoundError: If the file does not exist.
        json.JSONDecodeError: If the file is not valid JSON.
    """
    path = Path(filepath)
    if not path.exists():
        raise FileNotFoundError(f"File not found: {filepath}")
    content = path.read_text()
    try:
        return json.loads(content)
    except json.JSONDecodeError as e:
        raise json.JSONDecodeError(
            f"Invalid JSON in file '{filepath}': {e.msg}",
            e.doc,
            e.pos,
        ) from e


def read_csv_as_dicts(filepath: str) -> list[dict[str, str]]:
    """Read a CSV file and return rows as a list of dictionaries.

    Raises:
        FileNotFoundError: If the file does not exist.
        csv.Error: If the file cannot be parsed as CSV.
    """
    path = Path(filepath)
    if not path.exists():
        raise FileNotFoundError(f"File not found: {filepath}")
    try:
        with open(filepath, newline="") as f:
            reader = csv.DictReader(f)
            return list(reader)
    except csv.Error as e:
        raise csv.Error(f"Failed to parse CSV file '{filepath}': {e}") from e
