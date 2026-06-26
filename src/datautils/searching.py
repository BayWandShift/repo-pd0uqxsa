"""Search algorithm implementations."""


def binary_search(sorted_items: list, target) -> int:
    """Find the index of a target in a sorted list using binary search.

    Returns:
        The index of the target, or -1 if not found.
    """
    left, right = 0, len(sorted_items) - 1

    while left <= right:
        mid = (left + right) // 2
        if sorted_items[mid] == target:
            return mid
        elif sorted_items[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    return -1


def linear_search(items: list, target) -> int:
    """Find the index of a target in a list using linear search.

    Returns:
        The index of the target, or -1 if not found.
    """
    for i, item in enumerate(items):
        if item == target:
            return i
    return -1
