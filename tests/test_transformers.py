"""Tests for stringutils.transformers module."""

from src.stringutils.transformers import (
    camel_to_snake,
    capitalize_words,
    reverse_string,
    snake_to_camel,
)


class TestCapitalizeWords:
    def test_lowercase(self):
        assert capitalize_words("hello world") == "Hello World"

    def test_mixed_case(self):
        assert capitalize_words("hELLO wORLD") == "Hello World"


class TestReverseString:
    def test_simple(self):
        assert reverse_string("hello") == "olleh"

    def test_empty(self):
        assert reverse_string("") == ""


class TestSnakeToCamel:
    def test_simple(self):
        assert snake_to_camel("hello_world") == "helloWorld"

    def test_multiple_words(self):
        assert snake_to_camel("one_two_three") == "oneTwoThree"


class TestCamelToSnake:
    def test_simple(self):
        assert camel_to_snake("helloWorld") == "hello_world"

    def test_multiple_words(self):
        assert camel_to_snake("oneTwoThree") == "one_two_three"
