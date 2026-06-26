"""Collection manipulation utilities."""

from collections import defaultdict
from collections.abc import Callable
from typing import Any


def flatten(nested_list: list) -> list:
    """Flatten a nested list into a single-level list."""
    result = []
    for item in nested_list:
        if isinstance(item, list):
            result.extend(flatten(item))
        else:
            result.append(item)
    return result


def chunk(items: list, size: int) -> list[list]:
    """Split a list into chunks of a given size.

    Raises:
        ValueError: If size is less than 1.
    """
    if size < 1:
        raise ValueError("Chunk size must be at least 1")
    return [items[i : i + size] for i in range(0, len(items), size)]


def unique(items: list) -> list:
    """Return unique elements preserving order."""
    seen: set = set()
    result = []
    for item in items:
        if item not in seen:
            seen.add(item)
            result.append(item)
    return result


def group_by(items: list, key_func: Callable) -> dict[Any, list]:
    """Group items by a key function."""
    groups: dict[Any, list] = defaultdict(list)
    for item in items:
        groups[key_func(item)].append(item)
    return dict(groups)
