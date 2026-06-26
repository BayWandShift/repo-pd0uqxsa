"""Tests for validators.types module."""

from src.validators.types import is_boolean_string, is_float, is_integer, is_numeric_string


class TestIsInteger:
    def test_valid_integers(self):
        assert is_integer("42") is True
        assert is_integer("-5") is True
        assert is_integer("0") is True

    def test_invalid_integers(self):
        assert is_integer("3.14") is False
        assert is_integer("abc") is False
        assert is_integer("") is False


class TestIsFloat:
    def test_valid_floats(self):
        assert is_float("3.14") is True
        assert is_float("-2.5") is True
        assert is_float("42") is True  # integers are valid floats

    def test_invalid_floats(self):
        assert is_float("abc") is False
        assert is_float("") is False


class TestIsNumericString:
    def test_integers(self):
        assert is_numeric_string("42") is True

    def test_floats(self):
        assert is_numeric_string("3.14") is True

    def test_non_numeric(self):
        assert is_numeric_string("abc") is False
        assert is_numeric_string("") is False


class TestIsBooleanString:
    def test_true_values(self):
        assert is_boolean_string("true") is True
        assert is_boolean_string("True") is True
        assert is_boolean_string("yes") is True
        assert is_boolean_string("1") is True

    def test_false_values(self):
        assert is_boolean_string("false") is True
        assert is_boolean_string("False") is True
        assert is_boolean_string("no") is True
        assert is_boolean_string("0") is True

    def test_non_boolean(self):
        assert is_boolean_string("maybe") is False
        assert is_boolean_string("2") is False
