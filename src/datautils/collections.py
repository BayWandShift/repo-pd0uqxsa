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
    """Group items by a key function.

    Raises:
        TypeError: If key_func is not callable.
        ValueError: If key_func raises for any item.
    """
    if not callable(key_func):
        raise TypeError(f"key_func must be callable, got {type(key_func).__name__}")
    groups: dict[Any, list] = defaultdict(list)
    for i, item in enumerate(items):
        try:
            key = key_func(item)
        except Exception as e:
            raise ValueError(
                f"key_func raised {type(e).__name__} for item at index {i}: {e}"
            ) from e
        groups[key].append(item)
    return dict(groups)
