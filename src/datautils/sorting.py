"""Sorting algorithm implementations."""


def bubble_sort(items: list) -> list:
    """Sort a list using bubble sort algorithm.

    Raises:
        TypeError: If items contain elements that cannot be compared.
    """
    if not items:
        return []
    result = items.copy()
    n = len(result)
    try:
        for i in range(n):
            swapped = False
            for j in range(0, n - i - 1):
                if result[j] > result[j + 1]:
                    result[j], result[j + 1] = result[j + 1], result[j]
                    swapped = True
            if not swapped:
                break
    except TypeError as e:
        raise TypeError(f"Cannot sort items with incomparable types: {e}") from e
    return result


def merge_sort(items: list) -> list:
    """Sort a list using merge sort algorithm.

    Raises:
        TypeError: If items contain elements that cannot be compared.
    """
    if len(items) <= 1:
        return items.copy()

    mid = len(items) // 2
    left = merge_sort(items[:mid])
    right = merge_sort(items[mid:])

    return _merge(left, right)


def _merge(left: list, right: list) -> list:
    """Merge two sorted lists.

    Raises:
        TypeError: If elements cannot be compared.
    """
    result = []
    i = j = 0
    try:
        while i < len(left) and j < len(right):
            if left[i] <= right[j]:
                result.append(left[i])
                i += 1
            else:
                result.append(right[j])
                j += 1
    except TypeError as e:
        raise TypeError(f"Cannot sort items with incomparable types: {e}") from e
    result.extend(left[i:])
    result.extend(right[j:])
    return result


def quick_sort(items: list) -> list:
    """Sort a list using quick sort algorithm.

    Raises:
        TypeError: If items contain elements that cannot be compared.
    """
    if len(items) <= 1:
        return items.copy()

    pivot = items[len(items) // 2]
    try:
        left = [x for x in items if x < pivot]
        middle = [x for x in items if x == pivot]
        right = [x for x in items if x > pivot]
    except TypeError as e:
        raise TypeError(f"Cannot sort items with incomparable types: {e}") from e

    return quick_sort(left) + middle + quick_sort(right)
