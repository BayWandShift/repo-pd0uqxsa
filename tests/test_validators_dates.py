"""Tests for validators.dates module."""

import pytest

from src.validators.dates import days_in_month, is_leap_year, is_valid_date


class TestIsValidDate:
    def test_valid_dates(self):
        assert is_valid_date(2024, 1, 1) is True
        assert is_valid_date(2024, 12, 31) is True
        assert is_valid_date(2024, 2, 29) is True  # leap year

    def test_invalid_year(self):
        assert is_valid_date(0, 1, 1) is False
        assert is_valid_date(-1, 1, 1) is False

    def test_invalid_month(self):
        assert is_valid_date(2024, 0, 1) is False
        assert is_valid_date(2024, 13, 1) is False

    def test_invalid_day(self):
        assert is_valid_date(2024, 1, 0) is False
        assert is_valid_date(2024, 1, 32) is False
        assert is_valid_date(2023, 2, 29) is False  # not a leap year


class TestIsLeapYear:
    def test_divisible_by_400(self):
        assert is_leap_year(2000) is True
        assert is_leap_year(1600) is True

    def test_divisible_by_100_not_400(self):
        assert is_leap_year(1900) is False
        assert is_leap_year(2100) is False

    def test_divisible_by_4_not_100(self):
        assert is_leap_year(2024) is True
        assert is_leap_year(2020) is True

    def test_not_divisible_by_4(self):
        assert is_leap_year(2023) is False
        assert is_leap_year(2025) is False


class TestDaysInMonth:
    def test_31_day_months(self):
        for month in [1, 3, 5, 7, 8, 10, 12]:
            assert days_in_month(2024, month) == 31

    def test_30_day_months(self):
        for month in [4, 6, 9, 11]:
            assert days_in_month(2024, month) == 30

    def test_february_leap_year(self):
        assert days_in_month(2024, 2) == 29

    def test_february_non_leap_year(self):
        assert days_in_month(2023, 2) == 28

    def test_invalid_month(self):
        with pytest.raises(ValueError):
            days_in_month(2024, 0)
        with pytest.raises(ValueError):
            days_in_month(2024, 13)
