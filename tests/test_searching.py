"""Tests for datautils.searching module."""

from src.datautils.searching import binary_search, linear_search


class TestBinarySearch:
    def test_found_middle(self):
        assert binary_search([1, 3, 5, 7, 9], 5) == 2

    def test_found_first(self):
        assert binary_search([1, 3, 5, 7, 9], 1) == 0

    def test_found_last(self):
        assert binary_search([1, 3, 5, 7, 9], 9) == 4

    def test_not_found(self):
        assert binary_search([1, 3, 5, 7, 9], 4) == -1

    def test_empty_list(self):
        assert binary_search([], 5) == -1

    def test_single_element_found(self):
        assert binary_search([5], 5) == 0

    def test_single_element_not_found(self):
        assert binary_search([5], 3) == -1


class TestLinearSearch:
    def test_found(self):
        assert linear_search([10, 20, 30, 40], 30) == 2

    def test_found_first(self):
        assert linear_search([10, 20, 30], 10) == 0

    def test_not_found(self):
        assert linear_search([10, 20, 30], 99) == -1

    def test_empty_list(self):
        assert linear_search([], 5) == -1

    def test_duplicates_returns_first(self):
        assert linear_search([1, 2, 2, 3], 2) == 1

    def test_strings(self):
        assert linear_search(["a", "b", "c"], "b") == 1
