"""Tests for mathutils.statistics module."""

import pytest

from src.mathutils.statistics import mean, median, mode, standard_deviation


class TestMean:
    def test_simple(self):
        assert mean([1, 2, 3, 4, 5]) == 3.0

    def test_single_element(self):
        assert mean([7]) == 7.0

    def test_floats(self):
        assert mean([1.5, 2.5]) == 2.0

    def test_empty_raises(self):
        with pytest.raises(ValueError):
            mean([])


class TestMedian:
    def test_odd_count(self):
        assert median([1, 3, 5]) == 3

    def test_even_count(self):
        assert median([1, 2, 3, 4]) == 2.5

    def test_single_element(self):
        assert median([42]) == 42

    def test_unsorted_input(self):
        assert median([5, 1, 3]) == 3

    def test_empty_raises(self):
        with pytest.raises(ValueError):
            median([])


class TestMode:
    def test_single_mode(self):
        assert mode([1, 2, 2, 3]) == 2

    def test_all_same(self):
        assert mode([5, 5, 5]) == 5

    def test_first_most_common(self):
        result = mode([1, 1, 2, 2, 3])
        assert result in (1, 2)

    def test_empty_raises(self):
        with pytest.raises(ValueError):
            mode([])


class TestStandardDeviation:
    def test_simple(self):
        result = standard_deviation([2, 4, 4, 4, 5, 5, 7, 9])
        assert abs(result - 2.0) < 0.01

    def test_all_same(self):
        assert standard_deviation([5, 5, 5, 5]) == 0.0

    def test_empty_raises(self):
        with pytest.raises(ValueError):
            standard_deviation([])
