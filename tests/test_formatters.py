"""Tests for stringutils.formatters module."""

import pytest

from src.stringutils.formatters import pad_left, pad_right, truncate, wrap_text


class TestTruncate:
    def test_short_text_unchanged(self):
        assert truncate("hi", 10) == "hi"

    def test_truncated(self):
        assert truncate("hello world", 8) == "hello..."

    def test_exact_length(self):
        assert truncate("hello", 5) == "hello"

    def test_custom_suffix(self):
        assert truncate("hello world", 8, suffix="~") == "hello w~"

    def test_max_length_too_short(self):
        with pytest.raises(ValueError):
            truncate("hello", 2, suffix="...")


class TestPadLeft:
    def test_pad_with_spaces(self):
        assert pad_left("hi", 5) == "   hi"

    def test_pad_with_char(self):
        assert pad_left("42", 5, "0") == "00042"

    def test_already_at_width(self):
        assert pad_left("hello", 5) == "hello"

    def test_longer_than_width(self):
        assert pad_left("hello", 3) == "hello"

    def test_invalid_fill_char(self):
        with pytest.raises(ValueError):
            pad_left("hi", 5, "ab")


class TestPadRight:
    def test_pad_with_spaces(self):
        assert pad_right("hi", 5) == "hi   "

    def test_pad_with_char(self):
        assert pad_right("hi", 5, ".") == "hi..."

    def test_already_at_width(self):
        assert pad_right("hello", 5) == "hello"

    def test_longer_than_width(self):
        assert pad_right("hello", 3) == "hello"

    def test_invalid_fill_char(self):
        with pytest.raises(ValueError):
            pad_right("hi", 5, "ab")


class TestWrapText:
    def test_simple_wrap(self):
        result = wrap_text("hello world foo bar", 11)
        assert result == ["hello world", "foo bar"]

    def test_single_word_per_line(self):
        result = wrap_text("hi there world", 5)
        assert result == ["hi", "there", "world"]

    def test_no_wrap_needed(self):
        result = wrap_text("short", 20)
        assert result == ["short"]

    def test_empty_string(self):
        result = wrap_text("", 10)
        assert result == []

    def test_invalid_width(self):
        with pytest.raises(ValueError):
            wrap_text("hello", 0)
