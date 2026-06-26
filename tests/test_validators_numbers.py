"""Tests for validators.numbers module."""

import pytest

from src.validators.numbers import in_range, is_even, is_positive, is_prime


class TestIsPrime:
    def test_prime_numbers(self):
        assert is_prime(2) is True
        assert is_prime(3) is True
        assert is_prime(5) is True
        assert is_prime(7) is True
        assert is_prime(13) is True
        assert is_prime(97) is True

    def test_non_prime_numbers(self):
        assert is_prime(0) is False
        assert is_prime(1) is False
        assert is_prime(4) is False
        assert is_prime(9) is False
        assert is_prime(100) is False

    def test_negative_numbers(self):
        assert is_prime(-1) is False
        assert is_prime(-7) is False

    def test_even_composite(self):
        assert is_prime(6) is False
        assert is_prime(8) is False


class TestIsEven:
    def test_even(self):
        assert is_even(0) is True
        assert is_even(2) is True
        assert is_even(-4) is True

    def test_odd(self):
        assert is_even(1) is False
        assert is_even(3) is False
        assert is_even(-7) is False


class TestIsPositive:
    def test_positive(self):
        assert is_positive(1) is True
        assert is_positive(0.1) is True

    def test_zero(self):
        assert is_positive(0) is False

    def test_negative(self):
        assert is_positive(-1) is False
        assert is_positive(-0.5) is False


class TestInRange:
    def test_within_range(self):
        assert in_range(5, 1, 10) is True

    def test_at_boundaries(self):
        assert in_range(1, 1, 10) is True
        assert in_range(10, 1, 10) is True

    def test_outside_range(self):
        assert in_range(0, 1, 10) is False
        assert in_range(11, 1, 10) is False

    def test_invalid_range(self):
        with pytest.raises(ValueError):
            in_range(5, 10, 1)
