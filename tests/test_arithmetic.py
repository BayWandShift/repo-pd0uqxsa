"""Tests for mathutils.arithmetic module."""

import pytest

from src.mathutils.arithmetic import add, divide, multiply, subtract


class TestAdd:
    def test_positive_numbers(self):
        assert add(2, 3) == 5

    def test_negative_numbers(self):
        assert add(-1, -1) == -2

    def test_zero(self):
        assert add(0, 5) == 5


class TestSubtract:
    def test_positive_numbers(self):
        assert subtract(5, 3) == 2

    def test_negative_result(self):
        assert subtract(3, 5) == -2


class TestMultiply:
    def test_positive_numbers(self):
        assert multiply(3, 4) == 12

    def test_by_zero(self):
        assert multiply(5, 0) == 0


class TestDivide:
    def test_even_division(self):
        assert divide(10, 2) == 5.0

    def test_division_by_zero(self):
        with pytest.raises(ZeroDivisionError):
            divide(10, 0)
