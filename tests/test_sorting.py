"""Tests for datautils.sorting module."""

from src.datautils.sorting import bubble_sort, merge_sort, quick_sort


class TestBubbleSort:
    def test_unsorted(self):
        assert bubble_sort([3, 1, 4, 1, 5]) == [1, 1, 3, 4, 5]

    def test_already_sorted(self):
        assert bubble_sort([1, 2, 3, 4, 5]) == [1, 2, 3, 4, 5]

    def test_reverse_sorted(self):
        assert bubble_sort([5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5]

    def test_empty(self):
        assert bubble_sort([]) == []

    def test_single_element(self):
        assert bubble_sort([42]) == [42]

    def test_duplicates(self):
        assert bubble_sort([3, 3, 1, 1, 2]) == [1, 1, 2, 3, 3]


class TestMergeSort:
    def test_unsorted(self):
        assert merge_sort([3, 1, 4, 1, 5]) == [1, 1, 3, 4, 5]

    def test_already_sorted(self):
        assert merge_sort([1, 2, 3, 4, 5]) == [1, 2, 3, 4, 5]

    def test_reverse_sorted(self):
        assert merge_sort([5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5]

    def test_empty(self):
        assert merge_sort([]) == []

    def test_single_element(self):
        assert merge_sort([42]) == [42]

    def test_negative_numbers(self):
        assert merge_sort([-3, -1, -4]) == [-4, -3, -1]


class TestQuickSort:
    def test_unsorted(self):
        assert quick_sort([3, 1, 4, 1, 5]) == [1, 1, 3, 4, 5]

    def test_already_sorted(self):
        assert quick_sort([1, 2, 3, 4, 5]) == [1, 2, 3, 4, 5]

    def test_reverse_sorted(self):
        assert quick_sort([5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5]

    def test_empty(self):
        assert quick_sort([]) == []

    def test_single_element(self):
        assert quick_sort([42]) == [42]

    def test_strings(self):
        assert quick_sort(["banana", "apple", "cherry"]) == ["apple", "banana", "cherry"]
